# EPIC-009P — Cài đặt `fx`: FX-01 đến FX-10 và các chuyển cảnh, mỗi cái có ảnh vàng

**Status:** 🟡 In progress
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
- [ ] 0. **Thiết kế viết cùng lúc (D-075):** `tools/vidkit/docs/modules/<mô-đun>.md` của fx được viết hoặc cập nhật trong cùng commit với mã, có sơ đồ Mermaid đã kiểm cú pháp (lớp trừu tượng và cài đặt; luồng chính), mục chuyển từ mã cũ và nhật ký rà soát; đối chiếu hợp đồng chung CONTRACTS.
- [ ] 1. Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Mỗi hiệu ứng một class, tham số, docstring có ví dụ chạy, ảnh vàng; thêm hiệu ứng giả để kiểm VK-14. (Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó.) Phục vụ R-14, R-19 và C1 qua D-067.


## 4. Approach
Làm theo thiết kế đã duyệt, test trước, bốn tầng, mỗi hợp đồng một bộ ca kiểm; theo quy tắc mã.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/fx/` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.

## Resume
Bắt đầu 2026-11-12. **Đã có:** `Effect` và danh mục `docs/fx/README.md` (D-078) với test giữ khớp mã; mười ba hiệu ứng bản đầu (FX-11 ở `scene`) kèm ảnh vàng từng cái (VK-13 ra khỏi `PENDING`); cổng `SoundMixer` và bộ trộn ffmpeg; lệnh `python -m vidkit fx-demos` dựng 13 clip mẫu kèm tiếng động ở `tools/vidkit/demos/fx/`; `modules/fx.md` v0.1 có hai sơ đồ Mermaid đã kiểm. Đã sửa theo nhận xét của owner (2026-11-12): thẻ FX-07, tuyến cong FX-08, thước ngang FX-04, lề FX-06, vòng kính lúp FX-05 (vòng nhỏ khoanh đúng vùng vòng lớn hiện, test so điểm ảnh). Bốn tầng xanh: 62 đơn vị, 143 mô-đun, 14 tích hợp, 6 hồi quy. **Việc kế tiếp:** nhận xét tiếp của owner về từng hiệu ứng và mức tiếng; rà soát độc lập (D-070) cho nhóm P; chuyển quy tắc kênh (VK-15, VK-16, trần FX-01) vào gói ngách (EPIC-009V); hợp đồng chung cho `Transition` (`test_every_transition_satisfies_the_contract`).
