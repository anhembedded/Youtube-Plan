# TASK-017 — Tinh chỉnh kỹ thuật viết và kiểm giọng ở Tầng 5

**Status:** ✅ Done (2026-11-27)
**Task type:** Design
**Reasoning demand:** High — giữ điều kiện chứng cứ và phê duyệt qua bốn tầng
**Readiness:** Ready — Owner đã chỉ định phạm vi và ca đối chiếu
**Priority:** P1
**Board:** Ba lượt viết theo giọng ngách, khớp bản lời và bàn giao timing theo tình trạng đo thực.
**Source:** “OWNER DIRECTION — WORKFLOW-05 FINAL CREATIVE REFINEMENT”, 2026-11-27
**Risk:** 🟡 — kiểm cấu trúc hồ sơ riêng với chất lượng giọng phát ra
**Size:** M — cập nhật quy trình chung, mẫu, công cụ và bàn giao

## 1. Context and problem

Layer 5 dùng chung cần kiểm độ chính xác, nhịp nói và chất lượng bàn giao trong khi thực thi bản sắc của từng ngách.

### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Phiên bản |
| :--- | :--- | :--- | :--- |
| Chỉ đạo Owner | Toàn văn | Authoritative | 2026-11-27 |
| [WORKFLOW_05](../../Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_05_SCRIPTWRITING.md), D-160 và D-165 | Pass, kiểm toán, timing và bàn giao | Authoritative | Trước thay đổi `43c209a7` |
| Ba tập Strategic Hamlet Program và D-167 | Văn phong và tương thích parser | Reference | `43c209a7` |

### 1.4 Scope

- **In-scope:** Workflow, mẫu 05 và 05b, hướng dẫn, trình sàng lọc lời và bàn giao Tầng 6–8.
- **Out-of-scope:** Chỉnh video đã duyệt, thu giọng, thay đổi hồ sơ xuất bản.
- **Invariants to preserve:** Ba Pass A–C, QG-5, 24 mục D-160, hai tệp Tầng 5 và các cổng Owner.

## 3. Acceptance criteria

- [x] 1. Vai trò, Pass A–C, bảo toàn văn phong khi nén và kỳ vọng mở đầu thống nhất trong quy trình, mẫu và hướng dẫn. (D-168)
- [x] 2. Giữ quy nguồn, phạm vi, độ chắc chắn và luật cấm bịa trong cả EN và VI. (D-160, D-168)
- [x] 3. Đồng bộ lời, số đếm và giây từng beat qua AA-22 và AA-23. Tách tính toán, đo và nghe. (D-160, D-165, D-168)
- [x] 4. Xác minh tương thích parser, quy tắc, biểu mẫu và các lựa chọn sáng tạo bằng đối chiếu văn bản và ca thử. (D-168)

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 4 | Sinh hồ sơ bằng `init_video.py` | Bốn tổ hợp sinh đúng tệp | Long/short × EN/VI, đúng 8 tệp 05 và 05b, không còn token trình sinh. | Pass |
| 4 | Quy tắc và parser | Giữ mã, nhãn và định dạng đã dùng | Giữ `FULL_SCRIPT_V3`, dấu mốc của template, ID quy tắc, 24 mục AA, 11 hàng NR và nội dung giống nhau của 10 hàng QG-5 trong mẫu và workflow. Ca `## 4` cũ vẫn đọc được. | Pass |
| 1 | Trình sàng lọc | Cảnh báo chỉ có vai trò tư vấn | Lời mời nhìn khớp nối không kích hoạt NR-10. Câu dài kích hoạt REVIEW tư vấn. Cụm hành chính trong VI kích hoạt NR-6. Beat chỉ có hình không đóng góp câu. | Pass |
| 3 | AA-22, AA-23 | Phát hiện lệch lời và tính đúng giây | Ca thử EN chuẩn hóa mã, thẻ và số cho cùng lời. Bốn biến thể thêm, bỏ, đổi số hoặc nâng độ chắc chắn cho kết quả khác. Chính sách thẻ đã cấu hình chấp nhận thẻ cho phép và từ chối khi danh sách rỗng. Kiểm phép tính EN và VI ở tốc độ cùng đơn vị, cộng khoảng giữ hình một lần. | Pass |
| 4 | Ba hồ sơ AMN-13 (chỉ đọc) | Parser giữ văn bản và độ dài đã trích | Trước và sau giữ nguyên văn bản trích xuất và vector độ dài. Tập 1 có 87 câu / 1.192 đơn vị sàng lọc, Tập 2 có 73 / 1.008, Tập 3 có 91 / 1.171. | Pass |
| 3 | Âm thanh và cú pháp TTS | Tách dự tính, đo và nghe | Ca kiểm mẫu xác nhận các ô tính, đo thử, đo giọng đúng cấu hình và nghe tách riêng. Không sinh hoặc nghe giọng. Truy cập tài liệu web ElevenLabs nhận 403. Mỗi dự án xác minh cú pháp của model đang cấu hình trước khi áp dụng. | Đạt kiểm cấu trúc và trạng thái, chưa đo âm |

- **Independent review:** Không bắt buộc cho cập nhật quy trình này. Kiểm tương thích kỹ thuật và đối chiếu văn bản, các cổng duyệt độc lập ở Tầng 7 và 8 tiếp tục áp dụng khi sản xuất.

### Ca đối chiếu sáng tạo

| Ca thử | Kết quả theo quy trình đã sửa |
| :--- | :--- |
| Văn kể lịch sử điện ảnh có căn cứ | Cho phép cánh đồng và hàng rào trở lại ở Tập 1. Nguồn quyết định những gì lời dẫn có thể nói về vật chứng, thời tiết và tâm lý. |
| Giọng lịch sử điềm tĩnh, phần kết có dư âm | Tập 2 có thể giữ câu “The fields they worked and the places they still called home could lie on the other side.” Chi tiết gợi hệ quả qua hàng rào và giữ chữ “could”. |
| Chính xác, dễ theo dõi | Tập 3 tách số đã báo cáo, dự phóng và các nhóm khảo sát. QG-5 vẫn yêu cầu phản chứng và bối cảnh cho người nghe lần đầu. |
| Hiện vật và nét hóm hỉnh | AMN-8 có thể dẫn mắt vào một vết mòn và dùng nét hóm hỉnh hợp giọng. Mọi diễn giải chức năng vẫn giữ quy nguồn và độ chắc chắn. |
| Giải thích tuyến tính | AMN-14 có thể lần theo nguyên nhân, phản ứng và kết quả bằng sơ đồ theo thứ tự, rồi chốt cơ chế khi đã đủ hiểu. |
| Câu dài và beat chỉ có hình | Một câu dài, rõ, trong giới hạn đã duyệt có thể giữ dù NR-5 báo REVIEW. Beat quan sát có thể giữ nguyên cửa sổ hình, với 0 đơn vị lời và không có khối TTS. |
| Một phương án mở | Workflow, mẫu 05 và QG5-CRIT-6 chấp nhận một phương án có lý do khi không còn lựa chọn ý nghĩa. |
| Tình trạng âm thanh tạm tính | QG-5 có thể dùng ước tính trong phạm vi cho phép. Tầng 7 ghi người chịu trách nhiệm và minh chứng cần có, rồi Tầng 8 nghe và đo trên bản đúng cấu hình. |

## Notes

Chỉ áp dụng cho hồ sơ mới hoặc phần chịu tác động khi cần quay lui. Ba tập được dùng như tham chiếu biên tập. Đây là kiểm tương thích văn bản, chưa xác nhận bản thu hay bản công bố. [D-168](../../Docs/Decisions/D-168_layer5-scriptwriting-and-voice-refinement.md)
