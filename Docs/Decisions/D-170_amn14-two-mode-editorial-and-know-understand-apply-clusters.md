# D-170 — AMN-14: Hai chế độ biên tập, Cụm nội dung 3 cấp linh hoạt (Know → Understand → Apply), Pilot Cấp 1 & Cập nhật C3

**Scope:** Toàn dự án ([Clarify `C3`](../Project-Management/Initiation-phase/Clarify/Clarify.md#51-constraints), [Approach §7](../Project-Management/Initiation-phase/Approach.md#7-risk-register), [Strategy §3](../Project-Management/Strategy.md)), [AMN-14](../Niches/AMN-14_Everything-Explained/Niche.md), [EPIC-023](../../Tasks/epics/EPIC-023_derisk-everything-explained/README.md)
**Date:** 2026-11-27
**Status:** Accepted
**Decided by:** The owner qua `OWNER STRATEGIC REVIEW — AMN-14` và phiên `/grill-me` (chat, 2026-11-27, [SRC-510](../README.md#7-source-register))
**Amends:** [Clarify §5.1 (`C3`)](../Project-Management/Initiation-phase/Clarify/Clarify.md#51-constraints), [D-158 §3](D-158_amn14-gate2-pass-and-topic09-pilot.md#3-decision), `AMN-14/rules/01_EDITORIAL_RULES.md`

---

## 1. Bối cảnh

Tập thử đầu tiên `TOPIC-09` (*chạy rô-đai xe mới*) khi gộp chung ba nhu cầu khán giả vào một video dài đơn lẻ (cần biết làm gì ngay, muốn hiểu cơ chế sâu bên trong động cơ, và cần tra thông số riêng theo mẫu xe) đã phải quay lui nhiều vòng (`01_EDITORIAL_DIRECTION.md` tới `v0.5`; `03_DIRECTOR_BLUEPRINT.md`, `04_STORY_ARCHITECTURE.md` và `05_SCRIPT.md` tới `v0.3`). Owner đặt định hướng tổng thể **một nền tri thức dùng chung — nhiều video độc lập — các mức độ sâu khác nhau — ứng dụng thực tế cho từng sản phẩm cụ thể** để xây dựng thư viện kiến thức tiếng Việt đáng tin cậy cho `ConMeoBietBoi`.

---

## 2. Quyết định Chính thức (`SRC-510`)

1. **Hai chế độ biên tập linh hoạt cho `AMN-14` (không khóa cứng 1 công thức):**
   - **Chế độ A — Cụm Thực hành 3 Cấp (`KNOW → UNDERSTAND → APPLY`):** Áp dụng linh hoạt cho các chủ đề gắn quyết định sử dụng/bảo dưỡng thực tế (*không bắt buộc mọi chủ đề đều có đủ 3 cấp*):
     - **Cấp 1 — KNOW:** Nguyên lý tầng cao, lợi ích, rủi ro và nhận thức thực dụng cho khán giả phổ thông; áp dụng `[ED-07]` (*Action-First* nếu phù hợp nhu cầu người xem).
     - **Cấp 2 — UNDERSTAND:** Khám phá cơ chế bên trong (*Curiosity / Mechanism Hook*) với độ sâu kỹ thuật và sơ đồ trực quan phù hợp.
     - **Cấp 3 — APPLY:** Chủ yếu gồm **các video dài `16:9` độc lập cho từng mẫu xe cụ thể** (vd *Honda Vision, Honda Wave Alpha, Yamaha Sirius, Honda Future* và các mẫu chọn qua nghiên cứu thị trường & nhu cầu tìm kiếm Việt Nam), thời lượng tự nhiên `~4–5 phút` khi tư liệu xứng đáng theo [D-163](D-163_remove-long-form-duration-cap-natural-runtime.md) (tuyệt đối không kéo dài phạm vi chỉ để đủ phút); video so sánh theo hãng là tùy chọn khi mang lại giá trị riêng biệt.
   - **Chế độ B — Giải mã Cơ chế / Hiện tượng thuần (`Understand`):** Dành cho các chủ đề công nghệ, vật lý, sự kiện thuần tò mò (*nổ bình gas, mã hóa đầu cuối, sóng âm guitar, mô phỏng game...*), giữ *Curiosity / Hidden Mechanism Hook* mà không ép theo khuôn 3 cấp hay `Action-First`.
2. **Shorts (`9:16`) là định dạng phân phối, không phải một cấp kiến thức:** Shorts có thể được cắt/biên tập từ bất kỳ cấp nào (`Level 1`, `Level 2` hoặc `Level 3`); mỗi Short phải mang giá trị độc lập hoàn chỉnh và dẫn tới video dài liên quan nhất; **không mặc định giả định phễu Shorts → Long có hiệu quả khi chưa có số liệu phân tích chứng minh**.
3. **Không dựng ranh giới kiến thức giả tạo & giữ độc lập từng video:**
   - Không cấm tuyệt đối thuật ngữ kỹ thuật ở Cấp 1; chỉ đưa phần chi tiết kỹ thuật cần thiết để người xem hiểu đúng và quyết định an toàn, dành phần giải phẫu cơ khí sâu cho Cấp 2.
   - Không gộp chung động cơ, lốp và phanh thành một cơ chế chạy rà duy nhất; giữ tách biệt cơ chế và khuyến cáo hãng của từng bộ phận.
   - Mỗi video phải thực hiện trọn vẹn lời hứa khán giả của riêng nó; **không cố tình giấu thông tin thiết yếu để ép người xem qua tập khác**.
4. **Tái sử dụng nghiên cứu có biên giới nghiêm ngặt:** Tái sử dụng mệnh đề đã xác minh, minh họa kỹ thuật và Visual Masters `PRO-007` trên nền `02_SOURCE_DOSSIER.md` dùng chung, nhưng phải khóa chặt biên giới nguồn theo từng mẫu (`mẫu & biến thể`, `đời/năm áp dụng`, `tính hợp lệ tại thị trường Việt Nam`, `phiên bản & ngày phát hành HDSD`, `khuyến cáo chính xác của hãng`) — cấm suy diễn chéo giữa các mẫu khi thiếu bằng chứng.
5. **Thứ tự thực thi De-risk & Lưu trữ phiên bản cũ:**
   - **Bỏ và lưu trữ các bản nháp hỗn hợp trước đây** của `TOPIC-09` (giải quyết sai lệch phiên bản: `01_EDITORIAL_DIRECTION.md` ở `v0.5`, còn `03`/`04`/`05`/`05b` ở `v0.3`) vào `archive/mixed-single-video-2026-11-26/`, rà lại có chọn lọc `02_SOURCE_DOSSIER.md` và tài sản tái sử dụng được.
   - Hoàn thành trọn vẹn **Pilot 01 (`Level 1 — KNOW` `16:9`)** qua `HG-3` trước khi mở rộng sản xuất các tập Cấp 2 và Cấp 3; lập sẵn lộ trình cụm ngay nhưng không sản xuất hàng loạt trước khi rút bài học từ Pilot 01; chỉ gắn liên kết chéo khi video đồng hành đã tồn tại.
6. **Cập nhật quỹ thời gian `Clarify C3` (`35 giờ/tuần`):** Cập nhật `C3` từ `14 giờ/tuần` lên **`35 giờ/tuần` (`5 tiếng/ngày × 7 ngày`) là tổng công suất khai báo cho toàn bộ các kênh đang chạy** — **không phải định mức cam kết riêng cho `AMN-14`**; mức tải bền vững thực tế của `AMN-14` phải kiểm chứng bằng số đo giờ làm thật (`KPI-7`, `A33`).
7. **Không thêm cổng, tầng hay sản phẩm bắt buộc mới:** Giữ nguyên kiến trúc sản xuất 3 quy trình × 8 tầng của [D-141](D-141_three-process-8-layer-documentary-system.md).

---

## 3. Hệ quả

- Sửa `Clarify.md` (`C3`, `A9`), `Approach.md` (`R-18`, `R-40`), `Strategy.md` (`§3`), `Docs/README.md` (`§1..§7`), `AMN-14` (`Niche.md`, `rules/00..03`, `Topic-Pool.md`, `Discover.md`, `DECISIONS.md`, `TRACKING.md`), và `EPIC-023`.
- Tập trung thực thi **Pilot 01 (`Level 1 — KNOW`)** tại `chay-ro-dai-xe-moi-2026` theo đúng quy trình 8 tầng hiện hành.
