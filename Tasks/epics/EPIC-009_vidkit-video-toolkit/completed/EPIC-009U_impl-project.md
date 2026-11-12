# EPIC-009U — Mốc 3: cài đặt `project`, gốc ghép nối, CLI, manifest, sổ tài nguyên

**Status:** ✅ Done (2026-11-12)
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🟡 — đổi mã làm hình hay âm thanh lệch bản đang dùng; chặn bằng ảnh vàng và test hồi quy
**Size:** M — mã, test bốn tầng và đo; chi tiết sau khi duyệt thiết kế
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009S, EPIC-009T

---

## 1. Context and problem

### 1.1 Context
Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Thay `build.py`; dựng video 07 bằng một lệnh; manifest giản đồ 1. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mã hiện nay chưa đạt chuẩn mô-đun, tiêm phụ thuộc và test bốn tầng của D-069 | Trạng thái chung, hàm đóng và thiếu test | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi VK-20, VK-31, VK-44, VK-45 có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [x] 0. **Thiết kế viết cùng lúc (D-075):** `tools/vidkit/docs/modules/<mô-đun>.md` của project được viết hoặc cập nhật trong cùng commit với mã, có sơ đồ Mermaid đã kiểm cú pháp (lớp trừu tượng và cài đặt; luồng chính), mục chuyển từ mã cũ và nhật ký rà soát; đối chiếu hợp đồng chung CONTRACTS.
- [x] 1. Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Thay `build.py`; dựng video 07 bằng một lệnh; manifest giản đồ 1. (Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó.) Phục vụ R-14, R-19 và C1 qua D-067.
- [x] 2. Rà soát độc lập cho nhóm task S, T, U: một lượt đọc và chạy riêng, không phải người viết mã, kiểm mã theo thiết kế đã duyệt, quy tắc mã và bốn tầng test; phát hiện chặn đã sửa; kết quả ghi ở mục Notes của task này (D-070).


## 4. Approach
Làm theo thiết kế đã duyệt, test trước, bốn tầng, mỗi hợp đồng một bộ ca kiểm; theo quy tắc mã.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`).

## 6. Verification (kết quả)
Bốn tầng test xanh trên Linux (92 đơn vị, 267 mô-đun, 32 tích hợp, 9 hồi quy). **Chạy tay `video-make` trên `VP-001`:** một lệnh làm năm bước, thoát 0, 119 ms mỗi khung, cả lệnh 6 phút 5 giây, tệp 10,6 MB, −14,0 LUFS, đỉnh −1,4 dBTP, lint sạch, kiểm tệp khớp, không hàng `FLAG`; ghi `produce/VP-001_en/build-manifest.json` (mã băm giọng và phụ đề trùng manifest cũ của `build.py`); `video-check` báo VP-001 và VP-002 đầy đủ. Chưa chạy trên Windows; test "manifest viết trên Windows đọc được trên Linux" mô phỏng bằng đường dẫn có `\\` và dòng `\r\n`, chưa phải một máy Windows thật.

## Notes (written when done)
- **Rà soát độc lập (D-070):** tác nhân mới, cùng loại mô hình, ngữ cảnh riêng, 11 đột biến (10 bị bắt). Không chặn. **Cần sửa, đã sửa:** `video-make` chưa có test (nay có `TestVideoMake`: thứ tự, dừng ở bước hỏng, `FLAG` thoát 1 nhưng vẫn ghi manifest, phụ đề được manifest bảo chứng không bị làm lại); `check` đổ với manifest đúng JSON sai hình (nay `MANIFEST-INVALID`); phụ đề đã duyệt có thể bị làm lại sau checkout mới vì so giờ tệp (nay bỏ qua bước khi manifest còn khớp); mã băm đầu ra chưa có test. **Nhỏ, đã sửa:** đầu vào thiếu hoặc ngoài kho là lỗi nêu tệp, thiếu video là lỗi có cách sửa, băm theo khối, manifest cũ bị xóa khi bắt đầu dựng lại (dựng hỏng không để lại bản ghi của lần trước), hàng `FLAG` hiện thành cảnh báo ở `video-check`, hằng ngưỡng khoảng nghỉ và bước tờ ghép có nguồn ở một chỗ.
- **Guard:** `check_docs.py` mục 7d, 7e chỉ đọc `build-manifest*.json` ở thư mục video, không đọc `produce/`, nên manifest mới không làm guard sai; ngược lại guard chưa khóa bằng manifest của kit (cần owner quyết khi bỏ `build.py`, ghi ở `project.md` §10).
- **Chưa làm, theo dõi:** manifest khóa cả tệp kịch bản thay vì phần lời đọc (D-056); phiên bản `vidkit` chưa ghi vào manifest; bộ nhớ đệm (VK-33) và xuất dòng thời gian (VK-35) chờ lý do đo được; hằng của kênh trong lệnh (`STILL_SECONDS`, `LUMA_FLOOR`, hồ sơ rà soát) chờ gói ngách (EPIC-009V).
- Một lượt rà soát cùng loại mô hình, chưa phải kiểm tra độc lập thật; lượt kiểm tra của owner ở EPIC-009L.
