# EPIC-009V — Mốc 4: cài đặt `niche` và năm tình huống mẫu, bản đồ

**Status:** ✅ Done (2026-11-12)
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🟡 — đổi mã làm hình hay âm thanh lệch bản đang dùng; chặn bằng ảnh vàng và test hồi quy
**Size:** L — mã, test bốn tầng và đo; chi tiết sau khi duyệt thiết kế
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009U

---

## 1. Context and problem

### 1.1 Context
Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Hồ sơ AMN-8 và năm tình huống có ví dụ chạy và test. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mã hiện nay chưa đạt chuẩn mô-đun, tiêm phụ thuộc và test bốn tầng của D-069 | Trạng thái chung, hàm đóng và thiếu test | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi VK-17, VK-36, VK-37, VK-38 có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [x] 00. **Gói ngách cắm vào được (D-077):** cơ chế đăng ký và chọn gói theo tên; gói AMN-8 chứa hồ sơ, trần 50 MiB, quy tắc dòng nguồn và chống hình đứng yên của kênh hiện nay; các ngoại lệ tương ứng trong `test_no_hard_assumptions.py` bị xóa; một gói giả thứ hai (khổ ngang, không có dòng nguồn) dựng được video mà không sửa mã nào có sẵn (test).
- [x] 0. **Thiết kế viết cùng lúc (D-075):** `tools/vidkit/docs/modules/<mô-đun>.md` của niche được viết hoặc cập nhật trong cùng commit với mã, có sơ đồ Mermaid đã kiểm cú pháp (lớp trừu tượng và cài đặt; luồng chính), mục chuyển từ mã cũ và nhật ký rà soát; đối chiếu hợp đồng chung CONTRACTS.
- [x] 1. Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Hồ sơ AMN-8 và năm tình huống có ví dụ chạy và test. (Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó.) Phục vụ R-14, R-19 và C1 qua D-067.


## 4. Approach
Làm theo thiết kế đã duyệt, test trước, bốn tầng, mỗi hợp đồng một bộ ca kiểm; theo quy tắc mã.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/niche/` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`).

## 6. Verification (kết quả)
Bốn tầng test xanh trên Linux (92 đơn vị, 295 mô-đun, 34 tích hợp, 9 hồi quy). `PENDING` của bảng theo dõi yêu cầu rỗng: VK-17, VK-36, VK-38 có test. **Chạy tay `video-make` trên `VP-001` và `VP-002`** (hai ngôn ngữ, cùng tệp cảnh `scenes.json`): cả hai thoát 0, khoảng 110 và 117 ms mỗi khung, manifest mới ghi. Ngoại lệ `("project/impl/cli.py", CAP)` của `test_no_hard_assumptions.py` đã xóa. Gemini chạy 267 test mô-đun trên Windows: 266 xanh, một test thời gian tệp lệch do NTFS làm tròn 100 ns (đã sửa, bước 1 ms); đây là dữ liệu Windows đầu tiên, chưa có mức tích hợp và hồi quy.

## Notes (written when done)
- **Việc đã làm:** gói ngách `pack.json` (đọc theo tên ngách, mặc định tắt mọi quy tắc, khóa không ai đọc là lỗi, kiểu và miền được kiểm), gói AMN-8 mang các số trước đây nằm trong lệnh (trần 50 MiB, hình đứng 3 giây, sàn sáng 26, −14 LUFS, khoảng nghỉ giọng, kiểu phụ đề, mẫu kịch bản); chính sách bản đồ (VK-17) kiểm bản đồ được khai báo, hiệu ứng nào bắt buộc khai báo do gói quy định; năm tình huống mẫu (VK-37); một dòng thời gian hai ngôn ngữ (VK-38: `inputs.scenes`, `$lang`, `phrases`); phụ đề tô từng từ (VK-24, D-082) không thêm công cụ; `USAGE.md` hướng dẫn dùng kit.
- **Rà soát độc lập (D-070, D-082):** tác nhân mới, cùng loại mô hình, khoảng 25 đột biến. **Bốn chặn, đã sửa:** (1) loader không kiểm kiểu giá trị nên gõ chuỗi thay danh sách tắt âm thầm lệnh cấm bản đồ (nay kiểm kiểu và miền từng giá trị; test hồi quy); (2) regex hỏng hay có lặp lồng lặp làm treo (nay từ chối); (3) VK-17 không được áp trong bản dựng thật (nay quên khai báo bản đồ là lỗi `MAP-UNDECLARED`, VP-001 đã khai báo bản đồ của nó sau khi xem ảnh: chỉ đường bờ biển, một tỉnh tô sáng, hai nhãn; SPEC ghi luật ranh giới tỉnh là chưa kiểm); (4) `compose_video` chưa có test (nay kiểm trần ảnh, tiêu điểm camera, chặn bản đồ). **Cần sửa, đã sửa:** cue rỗng với tô từ ném `IndexError`; test tô từ yếu (nay có ranh giới theo ký tự, không còn điểm ảnh màu gốc trong từ được tô, và một đột biến dịch vị trí bị bắt); `$lang` thừa khóa, không phải đối tượng, hay `null`; thiếu cụm trong `phrases` báo sai nguyên nhân; trường hợp giọng ngôn ngữ thứ hai dài hơn; ghi chú "(archive photo)" thành tham số; tình huống mẫu kiểm đầu vào (nguồn rỗng, tuyến một điểm, camera ngoài bản đồ); `video-check` coi gói hỏng là lỗi; tên ngách rỗng hoặc ra ngoài thư mục.
- **Chưa làm, theo dõi:** luật ranh giới tỉnh của VK-17 (cần dữ liệu địa lý); kiểm ảnh bản đồ thật thay vì khai báo; kế thừa giữa các gói; `ReviewProfile()` mặc định là số của AMN-8 khi `video-review` chạy không có `--niche`; quét hằng số của `test_no_hard_assumptions.py` mới chỉ có kích thước khung và 50 MiB; tên cảnh `SC-1` trong các tình huống mẫu và ba hằng của lệnh mẫu `fx-demos`; chữ tiếng Việt trên hình của VP-002 (chỉ thẻ câu hỏi có bản Việt, theo kịch bản Việt).
- Một lượt rà soát cùng loại mô hình (owner chấp nhận ở D-082); lượt duyệt thiết kế của owner ở EPIC-009L.
