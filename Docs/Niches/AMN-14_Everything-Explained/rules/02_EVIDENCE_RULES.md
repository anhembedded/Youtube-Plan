# Tầng 0C — Quy chuẩn Bằng chứng, Nguồn & Bản quyền (Evidence Rules & Ethics)

- **Mã ngách:** `AMN-14`
- **Tên làm việc:** *Everything Explained*
- **Ngày ban hành:** 2026-11-26

---

## 1. Hệ thống Phân loại Bằng chứng Ba Mức (Khớp Chuẩn `F/I/H/U` của Hệ thống 8 Tầng)

Mọi thông tin trong Sổ nguồn (`02_SOURCE_DOSSIER.md`) và kịch bản phải phân định rạch ròi ba trạng thái nhận thức, không được xóa nhòa ranh giới khi kể chuyện:

| Mức trong `AMN-14` | Mã tương ứng Tầng 2 | Định nghĩa & Quy tắc sử dụng trong kịch bản |
| :--- | :--- | :--- |
| **`Confirmed` (Đã xác nhận)** | `F-n` (Fact) | Thông tin được nguồn đáng tin xác nhận trực tiếp. Được nêu như sự kiện thực tế kèm mã nguồn `SRC-n`. |
| **`Inferred` (Suy luận có cơ sở)** | `I-n` (Interpretation) | Suy luận logic/chuyên môn rút ra từ dữ liệu đã có, nhưng chưa được xác nhận trực tiếp bởi báo cáo kết luận. Bắt buộc nêu rõ là suy luận/nhận định và chủ thể lập luận. |
| **`Unknown` (Chưa đủ kết luận)** | `U-n` (Unknown) / `H-n` (Competing Hypothesis) | Thông tin chưa đủ bằng chứng để kết luận, hoặc còn tranh cãi/đang điều tra. Bắt buộc nói rõ giới hạn hiểu biết hiện tại; khi các nguồn mâu thuẫn, trình bày rõ sự khác biệt thay vì tự ý chọn một kết luận. |

---

## 2. Thứ bậc Ưu tiên Nguồn (Source Hierarchy)

1. **Cấp 1 (Ưu tiên cao nhất):** Tài liệu chính thức, báo cáo gốc, hồ sơ điều tra, dữ liệu gốc, thông báo kỹ thuật từ nhà sản xuất/tổ chức phát sinh sự việc.
2. **Cấp 2:** Nghiên cứu khoa học và tài liệu chuyên môn có phương pháp luận rõ ràng.
3. **Cấp 3:** Cơ quan chính phủ, tổ chức chuyên môn và chuyên gia có thẩm quyền.
4. **Cấp 4:** Báo chí uy tín có quy trình biên tập và kiểm chứng.
5. **Cấp 5 (Chỉ dùng dò xu hướng):** Cộng đồng trực tuyến và mạng xã hội (Reddit, X, Facebook, TikTok) **chỉ dùng để phát hiện xu hướng hoặc nhận biết quan điểm dư luận**, tuyệt đối không mặc định dùng làm bằng chứng cuối cùng.

---

## 3. Cấu trúc Bắt buộc của Hồ sơ Nguồn (`02_SOURCE_DOSSIER.md`)

Mỗi video bắt buộc ghi đủ 9 trường thông tin cho từng nhận định cốt lõi:
1. `Claim` (khẳng định trong video)
2. `Source` (nguồn và link/bản lưu)
3. `Source type` (loại nguồn theo thứ bậc 1–5)
4. `Publication date` (ngày xuất bản nguồn)
5. `Event date` (ngày xảy ra sự kiện — *bắt buộc tách riêng nếu khác ngày xuất bản*)
6. `Evidence` (trích dẫn/dữ liệu cụ thể từ nguồn)
7. `Reliability assessment` (đánh giá độ tin cậy và thiên lệch có thể có)
8. `Limitations` (giới hạn mẫu, bối cảnh, điểm khuyết)
9. `Status` (`Confirmed` / `Inferred` / `Unknown` tương ứng `F-n` / `I-n` / `U-n` / `H-n`)

- **Kiểm tra mốc thời gian sự kiện đương đại:** Khi làm chủ đề thời sự, bắt buộc kiểm tra diễn biến và tình trạng mới nhất ngay trước khi khóa kịch bản; nghiêm cấm dùng thông tin cũ như thể tình trạng hiện tại (`[RED-03]`).

---

## 4. Tiêu chuẩn Bản quyền Tư liệu Hình ảnh & Âm thanh

Tuân thủ nguyên tắc 3 tầng tư liệu ([D-113](../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md)) và ranh giới không làm lại từ clip người khác (`Clarify C1`):
1. **Ưu tiên cao nhất (`Tier B` — Tự chủ & Mở):**
   - Sơ đồ cơ chế, mô hình hệ thống, biểu đồ dữ liệu và đồ họa chuyển động do kênh tự dựng (`vidkit` + engine đồ họa `HTML5 + SVG + GSAP`, [D-155](../../../Decisions/D-155_pro007-html5-svg-gsap-playwright-motion-overlay.md)).
   - Hình/video tự quay bởi owner (thí nghiệm nhỏ, mạch nhúng, minh họa trên đàn guitar, góc bàn làm việc).
   - Ảnh/tư liệu thuộc phạm vi công cộng (Public Domain) hoặc `CC0` có kiểm tra nguồn gốc rõ ràng.
2. **Hàng rào đỏ (`Tier C` — Dừng lại hỏi Owner):**
   - Ảnh chụp báo chí hiện đại, ảnh hiện trường tai nạn, ảnh/video màn hình trò chơi điện tử, đoạn cắt từ kênh tin tức, đài truyền hình hoặc tài sản giữ bản quyền (`All Rights Reserved` / `CC BY-NC`).
   - Khi gặp tư liệu `Tier C`: ưu tiên thay thế bằng sơ đồ cơ chế tự vẽ (ghi rõ là hình minh họa cơ chế, không giả làm ảnh hiện trường theo `[RED-04]`) hoặc xin Owner duyệt riêng phương án bản quyền trước khi dùng.
