# AMN-14 — Everything Explained / ConMeoBietBoi (Giải thích cơ chế quanh ta)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 0.4 (2026-11-27: Chế độ biên tập 2 nhánh + Cụm `Know → Understand → Apply` linh hoạt & cập nhật `C3` tổng `35 giờ/tuần` theo [D-170](../../Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md)) · 0.3 (2026-11-26: Gate 2 PASS theo [D-158](../../Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md)) · 0.2 (2026-11-26) · 0.1 (2026-11-26) |
| Trạng thái | **Gate 2 PASS, ở De-risk ([D-158](../../Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md), ngoại lệ tạm thời 3 ngách)**; De-risk ở [EPIC-023](../../../Tasks/epics/EPIC-023_derisk-everything-explained/README.md); tập thử 01: [chay-ro-dai-xe-moi-2026](Videos/chay-ro-dai-xe-moi-2026/01_EDITORIAL_DIRECTION.md) |
| Nối với | [Luật Tầng 0 (`rules/00..03`)](rules/00_PROJECT_CONSTITUTION.md) · [Hồ sơ Kênh (`Channel/`)](Channel/README.md) · [Bể đề tài (`Topic-Pool`)](topic-pool/Topic-Pool.md) · [Theo dõi (`TRACKING`)](TRACKING.md) · [Quyết định (`DECISIONS`)](DECISIONS.md) · [Số đo (`Channel-Results`)](Channel-Results.md) · [Discover của ngách](Research/Discover.md) · [EPIC-022](../../../Tasks/epics/EPIC-022_discover-everything-explained/README.md) · [Clarify G1, G2, G3](../../Project-Management/Initiation-phase/Clarify/Clarify.md) · [AMN-11](../AMN-11_Software-Engineering-Thinking/Niche.md) |

## At a glance
**Định vị hiện hành (2026-11-30, D-190): Edutainment** — hai engine theo [rules/01 §1a](rules/01_EDITORIAL_RULES.md), persona ConMeoBietBoi theo [rules/03 §2a](rules/03_STYLE_GUIDE.md). KNOW – UNDERSTAND – APPLY và độ chính xác giữ nguyên; không thêm gate.

Kênh giải thích cơ chế tiếng Việt mang tên đề xuất **`ConMeoBietBoi`** (tên làm việc *Everything Explained*), định dạng chính `16:9` dài 8–12 phút hướng đường `8.000` giờ xem + Shorts `9:16` phễu ([D-157](../../Decisions/D-157_open-amn14-everything-explained-discover.md)), khóa 2 trụ cột khởi động **`PIL-01` (Công nghệ & Hệ thống số) + `PIL-02` (Kỹ thuật & Thế giới vật lý)**, đặt owner (**kỹ sư cơ điện tử**, tư duy trừu tượng/hệ thống, chuẩn giải thích **người trẻ lớp 9 vẫn hiểu vấn đề phức tạp**, `SRC-480`) làm trung tâm theo mức lộ mặt **Hybrid** (`Q-035`). Discover mỏng xong (`EPIC-022`): không có yếu tố loại ở lớp 0; chờ owner duyệt Gate 2 và quyết định có tạm dừng `AMN-8` hoặc `AMN-13` để mở De-risk hay không.

## 1. Định vị, tâm lý, xã hội (DA-1, DA-2, DA-3)
Tên `ConMeoBietBoi` sạch đối thủ trùng tên trên YouTube VN (`SRC-479`) và né được bẫy trùng 10/10 kết quả dạy guitar của `"kỹ sư chơi ghita"`; cần viết liền không dấu để giảm nhiễu sang `"Con Mèo Biết Bơi"` (nhạc thiếu nhi) và khóa rõ lời hứa cơ chế ở tiêu đề/banner (`R-37`). Bộ nguyên tắc người xem `AX-1..AX-8` nằm tại [Discover §4.2a](Research/Discover.md#42a-trải-nghiệm-người-xem-ax).

## 2. Hành vi trên nền tảng và thị trường (DA-4, DA-5)
Video giải thích cơ chế tiếng Việt nhiều lượt xem đa số là video dài 5–17 phút (`SRC-479`), nhiều video lớn đạt `100k–1,76M` lượt xem nhưng đa phần xuất bản 4–7 năm trước. YPP mở cho Việt Nam (`SRC-114`), từ `2027-02-01` cần `1.000` sub + `8.000` giờ xem (`SRC-340`). RPM tiếng Việt giữ `Unknown` (`CR-38`, `R-41`).

## 3. Nguồn và quyền (DA-6)
Kho `PIL-01` + `PIL-02` vượt 50 chủ đề (`CR-23` ✅); dùng tài liệu kỹ thuật công khai + 100% đồ họa tự dựng (`D-155`) và cảnh quay Hybrid của owner (`C1` ✅), tuân thủ 3 mức `Confirmed / Inferred / Unknown` ([rules/02_EVIDENCE_RULES.md](rules/02_EVIDENCE_RULES.md)).

## 4. Đối thủ (DA-7)
Kênh tổng hợp (`KIẾN THỨC THÚ VỊ`, `Tri Thức Nhân Loại`, `Soi Sáng`) mạnh ở bài nền tảng cũ; các chủ đề thời sự/chuyên sâu (`nổ bình gas`, `mã hóa đầu cuối`) ngập tin hiện trường báo chí hoặc hướng dẫn app (`SRC-479`), để trống góc kỹ sư bóc tách cơ chế.

## 5. Chính sách và rủi ro (DA-8)
Đạt chuẩn nguyên bản (`SRC-228`) và AI disclosure (`SRC-192`) nhờ giọng/mặt thật + đồ họa sơ đồ riêng. Rủi ro riêng đã ghi vào `Approach §7`: `R-37` (lệch tệp từ tên kênh), `R-38` (sai kiến thức ngoài mảng nhúng), `R-39` (thiếu kết luận gốc với tin thời sự), `R-40` (giờ làm `16:9` Hybrid vượt tải bền vững của `AMN-14` trong tổng `35 giờ/tuần` toàn các kênh, `C3`, [D-170](../../Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md)), `R-41` (RPM thấp).

## 6. Sản xuất và chi phí (DA-9)
Chi phí giọng/dựng ở De-risk là `0 USD` (tự thu + quay Hybrid đồ có sẵn + `vidkit` / `PRO-007` cục bộ); biến số rủi ro nhất là giờ sản xuất 1 tập dài (`A33`, đo `KPI-7` ở De-risk).

## 7. Hệ thống và phản chứng (DA-10, TR-1 đến TR-5)
Không đứt nguồn và giữ lợi thế bất đối xứng nhờ chuyên môn thật; hai bẫy cần phòng nhất là `TR-3` (dựng đồ họa quá tải so với thời gian bền vững trong tổng `35 giờ/tuần` toàn các kênh, `C3`) và `TR-5` (nản sớm trong 3 tháng đầu `16:9`). Chi tiết: [Discover §4 DA-10](Research/Discover.md#da-10-hệ-thống-và-phản-chứng).

## 8. Chấm theo Niche-Criteria
Lớp 0: `CR-36, CR-35, CR-40, CR-41` ✅; `CR-42` 🟡 (trục chính `16:9`, Shorts là phễu). Lớp 1: `CR-33, CR-32` ✅; `CR-31, CR-30, CR-43` 🟡. Lớp 2: `CR-23, CR-34` ✅; `CR-39, CR-37, CR-44, CR-24` 🟡; `CR-38, CR-22` ❔. Chi tiết: [Discover §5](Research/Discover.md#5-chấm-theo-niche-criteria).

## 9. Kết luận và bước tiếp
**Gate 2 đã duyệt (`D-158`) & Chuẩn hóa cụm linh hoạt (`D-170`):** Đang chạy Pilot 01 **Cấp 1 (`KNOW`)** cho cụm `TOPIC-09` ([chay-ro-dai-xe-moi-2026](Videos/chay-ro-dai-xe-moi-2026/01_EDITORIAL_DIRECTION.md) `v0.7`, [long/03_DIRECTOR_BLUEPRINT.md](Videos/chay-ro-dai-xe-moi-2026/long/03_DIRECTOR_BLUEPRINT.md) `v0.5` **đã rà, chờ Owner `🔴 HG-1`**) để đi trọn tới `HG-3` và đo `A33` trước khi mở rộng sang Cấp 2 và Cấp 3 từng mẫu xe. Chưa tạo kênh công khai hay chi tiền mua thiết bị.
