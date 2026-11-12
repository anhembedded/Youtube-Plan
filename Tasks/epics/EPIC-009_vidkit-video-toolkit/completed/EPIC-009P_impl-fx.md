# EPIC-009P — Cài đặt `fx`: FX-01 đến FX-10 và các chuyển cảnh, mỗi cái có ảnh vàng

**Status:** ✅ Done (2026-11-12)
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🟡 — đổi mã làm hình hay âm thanh lệch bản đang dùng; chặn bằng ảnh vàng và test hồi quy
**Size:** L — mã, test bốn tầng và đo; chi tiết sau khi duyệt thiết kế
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009N, EPIC-009O

---

## 1. Context and problem

### 1.1 Context
Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Mỗi hiệu ứng một class, tham số, docstring có ví dụ chạy, ảnh vàng; thêm hiệu ứng giả để kiểm VK-14. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mã hiện nay chưa đạt chuẩn mô-đun, tiêm phụ thuộc và test bốn tầng của D-069 | Trạng thái chung, hàm đóng và thiếu test | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi VK-11, VK-13, VK-14, VK-15, VK-16 có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [x] 0. **Thiết kế viết cùng lúc (D-075):** `tools/vidkit/docs/modules/<mô-đun>.md` của fx được viết hoặc cập nhật trong cùng commit với mã, có sơ đồ Mermaid đã kiểm cú pháp (lớp trừu tượng và cài đặt; luồng chính), mục chuyển từ mã cũ và nhật ký rà soát; đối chiếu hợp đồng chung CONTRACTS.
- [x] 1. Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Mỗi hiệu ứng một class, tham số, docstring có ví dụ chạy, ảnh vàng; thêm hiệu ứng giả để kiểm VK-14. (Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó.) Phục vụ R-14, R-19 và C1 qua D-067.


## 4. Approach
Làm theo thiết kế đã duyệt, test trước, bốn tầng, mỗi hợp đồng một bộ ca kiểm; theo quy tắc mã.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/fx/` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.

## 6. Verification (kết quả)
Bốn tầng trên Linux: 62 đơn vị, 148 mô-đun, 14 tích hợp, 6 hồi quy, đều xanh; `check_docs.py` xanh. Đã cài mười ba hiệu ứng (FX-01 đến FX-13) với mã `FX-nn` vĩnh viễn, lớp cơ sở `Effect`, danh mục `docs/fx/README.md` được test giữ khớp mã (D-078); mỗi hiệu ứng có ảnh vàng (VK-13); hợp đồng chung tự chạy cho lớp và chuyển cảnh (VK-47); cổng `SoundMixer` và bộ trộn ffmpeg; lệnh `fx-demos` và 13 clip mẫu kèm tiếng động ở `tools/vidkit/demos/fx/`, **owner đã xem và duyệt (2026-11-12)**; `modules/fx.md` v0.1 có hai sơ đồ Mermaid đã kiểm. Chưa chạy trên Windows.

## Notes (written when done)
- **Nhận xét của owner đã sửa:** thẻ FX-07 đè nhãn, tuyến FX-08 đơn điệu (nay cong, máy theo), thước FX-04 nhỏ (nay ngang, lớn), lề FX-06 sát, vòng kính lúp FX-05 không khớp (nay vòng nhỏ khoanh đúng vùng vòng lớn hiện, test so điểm ảnh).
- **Rà soát độc lập (D-070):** tác nhân mới, cùng loại mô hình, có đột biến thật. Không chặn; 4 cần sửa và 5 nhỏ; đã sửa gần hết (chi tiết ở `modules/fx.md` mục 11). **Chưa sửa (nhỏ):** hằng số hình học nhỏ trong hàm vẽ chưa là tham số; nhãn thước có thể tràn khung khi hộp sát mép; `Wipe` dựng dải bằng vòng lặp Python mỗi khung; bộ trộn tiếng không báo cắt đỉnh khi cộng nhiều tiếng hay tăng quá lớn, và `seconds = 0` không bị từ chối.
- **Quy tắc kênh còn nằm trong demo, không trong lõi:** trần 0,04 của FX-01, mức sàn 26/255 của mở mềm, nhãn và vị trí thẻ chuyển vào gói ngách ở EPIC-009V. VK-15 và VK-16 vẫn chờ `qa`.
- **Đo thời gian:** thời gian bộ test mô-đun tăng từ khoảng 4 giây lên khoảng 8 giây khi thêm hiệu ứng và bộ dựng clip mẫu (đã giảm cỡ khung trong test).
- Một lượt rà soát cùng loại mô hình, chưa phải kiểm tra độc lập thật.
