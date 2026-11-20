# Quy chuẩn 9 Cổng Kiểm Định Chất Lượng (Quality Gates QG-0 đến QG-8)

Căn cứ kiến trúc sản xuất phim tài liệu 3 quy trình × 8 tầng ([D-141](../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), [EPIC-017](../../../../Tasks/epics/EPIC-017_8-layer-documentary-directing-system/README.md)) và các chuẩn mực bất biến của Tầng 0A ([`00_PROJECT_CONSTITUTION.md`](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/00_PROJECT_CONSTITUTION.md)).

---

## 1. Nguyên tắc Vận hành Cổng & Cơ chế Đánh giá Nhị phân

| Trạng thái | Biểu tượng | Điều kiện xác lập | Quyền hạn & Hành động |
| :--- | :---: | :--- | :--- |
| **PASS** | 🟢 | Đạt 100% tiêu chí bắt buộc (`[MUST]`). Không còn lỗi Critical hoặc Major. | Được phép bàn giao hồ sơ sang tầng kế tiếp. |
| **REVISE** | 🟡 | Cơ sở nền tảng vững nhưng có 1–2 tiêu chuẩn nhỏ cần bổ sung/nén chữ/chỉnh sửa tại chỗ. | Bổ sung trực tiếp trong tầng hiện tại, tự kiểm lại trước khi chuyển cổng. |
| **BLOCKED** | 🔴 | Vi phạm lằn ranh đỏ ngách, thiếu bằng chứng xác thực, hổng cấu trúc dẫn dắt hoặc bị Owner từ chối. | Đình chỉ công việc; kích hoạt cơ chế quay lui (Backtrack) về đúng tầng gốc. |

### 1.1. Ba Cổng Cứng của Người Phụ trách (Human Gates - HG)
Nhằm bảo vệ thời gian của Owner và bảo đảm chất lượng tác phẩm, có 3 cổng phê duyệt trực tiếp:
1. 🔴 **HG-1 (tại Cổng QG-3):** Owner duyệt Bản thiết kế đạo diễn (`03_DIRECTOR_BLUEPRINT.md`) trước khi viết bất kỳ câu thoại kịch bản nào.
2. 🔴 **HG-2 (sau Cổng QG-7):** Owner duyệt **Gói Tiền kỳ hoàn chỉnh** (Kịch bản, Storyboard, Kế hoạch âm thanh và Bản đọc thử nháp `audio_dry_run`).
   - **Quy tắc D-053:** Owner chỉ duyệt `HG-2` **sau khi Hội đồng phản biện 5 vai ở Tầng 7 (`QG-7`) đã thẩm tra và ký PASS**. Cấm trình nộp sản phẩm chưa qua phản biện độc lập.
3. 🔴 **HG-3 (tại Cổng QG-8):** Owner nghiệm thu bản dựng video hoàn chỉnh (`.mp4`) trên thiết bị di động thật và duyệt gói xuất bản trước khi công chiếu.

### 1.2. Cơ chế Quay lui (Backtrack Matrix) & Quy tắc Hủy Hiệu lực (Reset Rule)
- Khi phát hiện lỗ hổng ở tầng sau, cấm tự ý vá víu cục bộ; bắt buộc quay lui về tầng chịu trách nhiệm gốc:

| Lỗ hổng phát hiện | Tầng cần quay lui | Cổng đích | Hành động bắt buộc |
| :--- | :---: | :---: | :--- |
| Thiếu dữ kiện / nguồn không độc lập / nghi ngờ ngụy tạo | Tầng 2 | `QG-2` | Cập nhật lại Sổ bằng chứng và tải tài liệu vào `Evidence/`. |
| Xung đột góc nhìn biên tập / nghịch lý không đứng vững | Tầng 1 | `QG-1` | Định nghĩa lại câu hỏi trọng tâm và ranh giới In/Out Scope. |
| Vỡ cảm xúc / hỏng nhịp / thừa beat | Tầng 4 hoặc 3 | `QG-4` / `QG-3` | Tái cấu trúc Sequence Map hoặc thiết kế lại Blueprint. |
| Thoại lê thê / lệch nhịp hình ảnh / suy diễn tâm lý | Tầng 5 | `QG-5` | Nén từ ngữ, rà soát lại căn cứ tư liệu của cảm xúc. |
| Lỗi phân cảnh / tư liệu vi phạm bản quyền / sai tỷ lệ | Tầng 6 | `QG-6` | Đổi phương án thị giác, thay thế ảnh hoặc chỉnh Spec mới. |

- **Quy tắc Reset Trạng thái:** Khi kích hoạt Backtrack về Cổng $k$, toàn bộ các cổng phía sau ($> k$) của biến thể đó (kể cả các cổng Human Gate đã duyệt trước đó) **tự động bị hủy hiệu lực và chuyển về trạng thái `🟡 Cần duyệt lại (Needs Re-approval)`**.

---

## 2. Danh mục Chi tiết 9 Cổng Kiểm Định Nhị phân

### Cổng QG-0: Thẩm định Đề tài & Bản sắc Ngách (Topic & Niche Fit)
- **Tầng sở hữu:** Tầng 0 (Hiến pháp & Luật Ngách).
- **Hồ sơ đầu vào:** Đề tài trong `topic-pool/Topic-Pool.md` hoặc đề xuất mới.
- **Hồ sơ đầu ra:** Bản ghi đề tài được chấp thuận trong kế hoạch sản xuất.

| Mã kiểm tra | Nội dung kiểm định | Bằng chứng xác minh bắt buộc | Pass/Fail | Hành động khi Fail |
| :--- | :--- | :--- | :---: | :--- |
| `[QG0-CRIT-1]` | Đề tài thuộc phạm vi thời kỳ lịch sử được phép (`[SCOPE-MAIN]` 1955–1975 hoặc `[SCOPE-PRE]` 1945–1954). | Trích dẫn mốc thời gian sự kiện. | [ ] | Loại bỏ đề tài hoặc ghi rõ nhãn tiền đề. |
| `[QG0-CRIT-2]` | Tồn tại nguồn tư liệu sơ cấp/thứ cấp khả thi có thể tiếp cận được. | Tối thiểu 2 nguồn lưu trữ hoặc công trình uy tín. | [ ] | Chuyển về danh sách chờ nghiên cứu thêm. |
| `[QG0-CRIT-3]` | Có nghịch lý nhận thức, góc khuất lịch sử hoặc giá trị tri thức mới mẻ. | Tóm tắt mâu thuẫn nhận thức trong 1 câu. | [ ] | Bác bỏ đề tài nếu chỉ là tóm tắt tiểu sử thông thường. |

---

### Cổng QG-1: Định hướng Biên tập (Editorial Direction)
- **Tầng sở hữu:** Tầng 1 (Quy trình 1: Nội dung & Chứng cứ).
- **Hồ sơ đầu vào:** Đề tài đã qua `QG-0` + Tài liệu khảo sát sơ bộ.
- **Hồ sơ đầu ra:** `01_EDITORIAL_DIRECTION.md` (theo mẫu chuẩn).

| Mã kiểm tra | Nội dung kiểm định | Bằng chứng xác minh bắt buộc | Pass/Fail | Hành động khi Fail |
| :--- | :--- | :--- | :---: | :--- |
| `[QG1-CRIT-1]` | Trả lời đầy đủ và thuyết phục 7 câu hỏi sàng lọc biên tập (Screening Questions). | Mục 1 trong file `01_EDITORIAL_DIRECTION.md`. | [ ] | Yêu cầu làm rõ từng câu hỏi còn bỏ ngỏ. |
| `[QG1-CRIT-2]` | Xác định rõ Câu hỏi Trọng tâm (Central Question) và Nghịch lý Dẫn chuyện (Paradox). | Tuyên ngôn nghịch lý tạo được sự tò mò tri thức mạnh mẽ. | [ ] | Viết lại câu hỏi trọng tâm, cấm đi theo lối mòn. |
| `[QG1-CRIT-3]` | So sánh tối thiểu 2 góc nhìn biên tập (Angle A vs Angle B) bằng bảng Trade-off. | Bảng ma trận so sánh ưu/nhược điểm và lý do chọn. | [ ] | Bổ sung phương án so sánh, cấm chọn góc nhìn đầu tiên. |
| `[QG1-CRIT-4]` | Phân định ranh giới In-Scope và Out-of-Scope dứt khoát bằng Editorial Razor. | Danh sách 3–5 điểm In-Scope và các điểm Out-of-Scope bị cắt bỏ. | [ ] | Cắt bỏ các chi tiết lan man không phục vụ câu hỏi chính. |
| `[QG1-CRIT-5]` | Phù hợp 100% Tôn chỉ Tầng 0A (`[INV-01]`, `[AXIS-MIL]` hoặc `[AXIS-HUM]`). | Đối chiếu với sứ mệnh và nguyên tắc không phán xét đạo đức. | [ ] | Chỉnh sửa định hướng nếu mang tính tuyên truyền. |

---

### Cổng QG-2: Sổ Bằng chứng & Hồ sơ Nguồn (Evidence Ledger & Dossier)
- **Tầng sở hữu:** Tầng 2 (Quy trình 1: Nội dung & Chứng cứ).
- **Hồ sơ đầu vào:** `01_EDITORIAL_DIRECTION.md` đã PASS `QG-1`.
- **Hồ sơ đầu ra:** `02_SOURCE_DOSSIER.md` và thư mục `Evidence/` của ngách.

| Mã kiểm tra | Nội dung kiểm định | Bằng chứng xác minh bắt buộc | Pass/Fail | Hành động khi Fail |
| :--- | :--- | :--- | :---: | :--- |
| `[QG2-CRIT-1]` | Phân loại 100% tuyên bố thành 4 mã chứng cứ: `F-n` (Fact), `I-n` (Interpretation), `H-n` (Hypothesis), `U-n` (Unverified). | Bảng phân loại chứng cứ đầy đủ mã định danh. | [ ] | Gán mã lại, cấm đánh tráo giai thoại thành Fact. |
| `[QG2-CRIT-2]` | Mỗi tuyên bố `F-n` có nguồn dẫn cụ thể (tác giả, tên tài liệu, cơ quan lưu trữ, số trang hoặc mã văn bản). | Cột nguồn chứng cứ trong sổ `02_SOURCE_DOSSIER.md`. | [ ] | Hạ cấp xuống `U-n` nếu không có xuất xứ cụ thể. |
| `[QG2-CRIT-3]` | Tài liệu nguồn dạng PDF/hình ảnh đã được lưu vào thư mục `Evidence/` của ngách. | Kiểm tra đường dẫn tệp thực tế trong thư mục `Evidence/`. | [ ] | Tải và lưu trữ tệp nguồn trước khi thông qua cổng. |
| `[QG2-CRIT-4]` | **Visual Integrity:** Phân loại rõ tư liệu hình ảnh thành nhóm Chứng minh (T1) vs Minh họa bối cảnh (T2). | Cột phân loại nhóm tư liệu T1–T7 trong danh mục hình. | [ ] | Ghi rõ nhãn "Minh họa" cho tư liệu nhóm T2. |
| `[QG2-CRIT-5]` | Mức độ bất định được ghi nhận minh bạch khi các nguồn độc lập mâu thuẫn nhau (`[RED-01]`). | Trình bày các luồng giả thuyết đối lập trong hồ sơ. | [ ] | Bổ sung các luồng dữ liệu mâu thuẫn, cấm kết luận áp đặt. |

---

### Cổng QG-3: Bản Thiết kế Đạo diễn (Director Blueprint) — 🔴 HUMAN GATE 1
- **Tầng sở hữu:** Tầng 3 (Quy trình 2: Đạo diễn & Sáng tác).
- **Hồ sơ đầu vào:** `01_EDITORIAL_DIRECTION.md` (QG-1) + `02_SOURCE_DOSSIER.md` (QG-2).
- **Hồ sơ đầu ra:** `03_DIRECTOR_BLUEPRINT.md`.

| Mã kiểm tra | Nội dung kiểm định | Bằng chứng xác minh bắt buộc | Pass/Fail | Hành động khi Fail |
| :--- | :--- | :--- | :---: | :--- |
| `[QG3-CRIT-1]` | Có đủ 6 module đạo diễn chuyên sâu: Core Idea, Emotional Arc, Info Reveal, Visual Grammar, Sound & Silence, Sensory Anchors. | Toàn bộ 6 module có nội dung đầy đủ, không bỏ trống. | [ ] | Bổ sung module còn thiếu. |
| `[QG3-CRIT-2]` | Xác định rõ Nhận thức bừng sáng (Cognitive Epiphany) giải mã nghịch lý Tầng 1. | Module 1 và Module 2 mô tả rõ bước chuyển nhận thức. | [ ] | Làm sắc nét bước ngoặt tư tưởng của bộ phim. |
| `[QG3-CRIT-3]` | Có Bản đồ khoảng lặng (Silence Mapping) duy trì Room Tone (-36 dB), tránh Dead Air. | Module 5 chỉ rõ các thời điểm cắt âm thanh chiến lược. | [ ] | Thiết kế lại nhịp thở âm thanh cho các trường đoạn nặng. |
| `[QG3-CRIT-4]` | Tự do sáng tạo điện ảnh ("không bóp cổ đạo diễn"), không bị trói buộc bởi công cụ dựng. | Ý đồ nghệ thuật hướng tới trải nghiệm tối ưu của khán giả. | [ ] | Xóa bỏ các thỏa hiệp kỹ thuật non nớt khỏi Blueprint. |
| `[QG3-CRIT-5]` | Tuyệt đối không chứa kịch bản lời thoại chi tiết hoặc câu dẫn MC. | Kiểm tra văn bản: chỉ chứa ý đồ đạo diễn và cấu trúc. | [ ] | Cắt toàn bộ lời thoại sang Tầng 5. |
| `[QG3-CRIT-6]` | **🔴 HUMAN GATE 1:** Được Owner trực tiếp xem xét và ký phê duyệt PASS trên file. | Chữ ký phê duyệt của Owner trong khối Approval Block. | [ ] | **DỪNG TOÀN BỘ QUY TRÌNH; CHỜ OWNER DUYỆT.** |

---

### Cổng QG-4: Cấu trúc Chuyện kể (Story Architecture)
- **Tầng sở hữu:** Tầng 4 (Quy trình 2: Đạo diễn & Sáng tác).
- **Hồ sơ đầu vào:** `03_DIRECTOR_BLUEPRINT.md` đã PASS `HG-1`.
- **Hồ sơ đầu ra:** `04_STORY_ARCHITECTURE.md`.

| Mã kiểm tra | Nội dung kiểm định | Bằng chứng xác minh bắt buộc | Pass/Fail | Hành động khi Fail |
| :--- | :--- | :--- | :---: | :--- |
| `[QG4-CRIT-1]` | Phim dài (`long`): Có Sequence Map (3 hồi / 5 phân đoạn); có Beat Sheet chi tiết. | Bảng Beat Sheet có cột Chức năng tâm lý và Mã chứng cứ. | [ ] | Bổ sung cấu trúc Sequence và chức năng từng beat. |
| `[QG4-CRIT-2]` | Phim ngắn (`short`): Có cấu trúc 4 nhịp chuẩn (Hook 0-3s, Context 3-15s, Twist 15-45s, Outro 45-60s). | Khung thời gian và điểm rơi kịch tính phân bổ hợp lý. | [ ] | Tái cấu trúc lại nhịp ngắn cho sắc bén. |
| `[QG4-CRIT-3]` | Phim Trục Con người: Triển khai tối thiểu 3 trong 5 câu hỏi `[HUM-SCHEMA]`. | Bảng đối chiếu Circumstance, Choice, Agency, Consequence, Memory. | [ ] | Bổ sung chiều sâu hoàn cảnh và số phận nhân vật. |
| `[QG4-CRIT-4]` | Tuyệt đối không chứa câu thoại hoàn chỉnh hoặc trích dẫn thoại đầy đủ. | Kiểm tra văn bản: chỉ chứa hành động và chức năng thông tin. | [ ] | Cắt bỏ câu thoại, chỉ giữ mô tả mục tiêu của beat. |

---

### Cổng QG-5: Kịch bản Hoàn chỉnh & Chuẩn bị Thu âm (Script & Voice)
- **Tầng sở hữu:** Tầng 5 (Quy trình 2: Đạo diễn & Sáng tác).
- **Hồ sơ đầu vào:** `04_STORY_ARCHITECTURE.md` đã PASS `QG-4`.
- **Hồ sơ đầu ra:** `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md`.

| Mã kiểm tra | Nội dung kiểm định | Bằng chứng xác minh bắt buộc | Pass/Fail | Hành động khi Fail |
| :--- | :--- | :--- | :---: | :--- |
| `[QG5-CRIT-1]` | Trải qua đủ 3 lượt viết: Pass A (Khung cấu trúc), Pass B (Thổi hồn điện ảnh), Pass C (Nén từ ngữ cho tai nghe). | Nhật ký 3 lượt viết trong file kịch bản. | [ ] | Viết lại lượt còn thiếu (đặc biệt là Pass C nén chữ). |
| `[QG5-CRIT-2]` | 100% dữ kiện lịch sử trong kịch bản đều có mã liên kết về Sổ bằng chứng (`[F-n]`, `[I-n]`...). | Cột mã chứng cứ đi kèm từng đoạn thoại. | [ ] | Bổ sung mã nguồn; nếu thiếu chứng cứ phải Backtrack về Tầng 2. |
| `[QG5-CRIT-3]` | **Cấm suy diễn tâm lý nhân vật (`[RED-03]`):** Không có câu thoại tự bịa nội tâm khi thiếu nhật ký/lời chứng. | Rà soát toàn bộ từ ngữ miêu tả cảm xúc nhân vật. | [ ] | Xóa bỏ suy diễn; để cảm xúc toát ra từ hành động thực tế. |
| `[QG5-CRIT-4]` | Tốc độ đọc (WPM) nằm trong ngưỡng chuẩn: Tiếng Anh 130–150 WPM, Tiếng Việt 180–210 WPM. | Bảng tính thời lượng ước tính khớp thời gian giọng đọc. | [ ] | Cắt tỉa từ ngữ thừa nếu vượt trần thời lượng. |
| `[QG5-CRIT-5]` | Tệp `05b_VOICE_PRODUCTION.md` có đủ bảng phiên âm danh từ riêng và xuất tệp đọc thử (`audio_dry_run`). | Kiểm tra file âm thanh đọc thử nháp trong thư mục dự án. | [ ] | Bổ sung từ điển phiên âm và chạy sinh file đọc thử. |

---

### Cổng QG-6: Phân cảnh Hình & Âm (Storyboard & Audio Design)
- **Tầng sở hữu:** Tầng 6 (Quy trình 2: Đạo diễn & Sáng tác).
- **Hồ sơ đầu vào:** `05_SCRIPT.md` đã PASS `QG-5`.
- **Hồ sơ đầu ra:** `06_VISUAL_STORYBOARD.md` và `06b_AUDIO_DESIGN.md`.

| Mã kiểm tra | Nội dung kiểm định | Bằng chứng xác minh bắt buộc | Pass/Fail | Hành động khi Fail |
| :--- | :--- | :--- | :---: | :--- |
| `[QG6-CRIT-1]` | Bảng phân cảnh điền đủ 10 trường thông tin cho từng shot (cú máy, chuyển động, ẩn dụ, nguồn/Spec, ánh sáng, chuyển cảnh, Safe Zone...). | Bảng phân cảnh chi tiết không có ô trống. | [ ] | Bổ sung các trường thông tin kỹ thuật còn thiếu. |
| `[QG6-CRIT-2]` | **Visual Integrity (`[RED-04]`):** 100% hình ảnh được phân loại T1–T7. Ảnh minh họa (T2) có nhãn ghi rõ; tuyệt đối không dùng AI tạo sinh giả mạo ảnh thời chiến. | Rà soát nguồn gốc toàn bộ tư liệu hình ảnh sử dụng. | [ ] | Thay thế ảnh vi phạm; dán nhãn minh họa cho ảnh T2. |
| `[QG6-CRIT-3]` | Thiết kế âm thanh 4 lớp (VO, BGM, Ambience/Room Tone, SFX) duy trì không gian nghe liên tục. | Bảng kế hoạch âm thanh chi tiết từng shot trong `06b`. | [ ] | Bổ sung lớp Room Tone (-36 dB) vào các khoảng lặng. |
| `[QG6-CRIT-4]` | Hình ảnh và âm thanh bổ trợ nghĩa độc lập, không minh họa từ ngữ hời hợt (*Mickey Mousing*). | Đánh giá tính đối thoại giữa lời kể và hình ảnh. | [ ] | Thiết kế lại shot hình mang tính ẩn dụ hoặc cung cấp dữ kiện mới. |

---

### Cổng QG-7: Kiểm duyệt Phản biện 5 Vai (5-Role Review) $\rightarrow$ 🔴 HUMAN GATE 2
- **Tầng sở hữu:** Tầng 7 (Quy trình 3: Sản xuất & Kiểm định).
- **Hồ sơ đầu vào:** Toàn bộ Gói Tiền kỳ (Kịch bản Tầng 5, Storyboard Tầng 6, File đọc thử nháp `05b`).
- **Hồ sơ đầu ra:** `07_REVIEW_REPORT.md`.

| Mã kiểm tra | Nội dung kiểm định | Bằng chứng xác minh bắt buộc | Pass/Fail | Hành động khi Fail |
| :--- | :--- | :--- | :---: | :--- |
| `[QG7-CRIT-1]` | Đủ 5 vai phản biện độc lập: Fact Auditor, Narrative Critic, Director Guardian, Assembly Engineer, Policy & Copyright Specialist. | 5 phần nhận xét và ký duyệt độc lập trong báo cáo. | [ ] | Bổ sung vai phản biện còn thiếu. |
| `[QG7-CRIT-2]` | Mọi khuyết tật được ghi đủ 6 trường: Vị trí, Cơ chế gốc, Hệ quả, Đề xuất xử lý, Đánh đổi (Trade-off), Trạng thái. | Bảng nhật ký khuyết tật chuẩn hóa trong `07_REVIEW_REPORT.md`. | [ ] | Điền đầy đủ cơ chế gốc và trade-off cho từng lỗi. |
| `[QG7-CRIT-3]` | Không còn bất kỳ khuyết tật mức `Critical` hoặc `Major` nào chưa được giải quyết. | Toàn bộ lỗi Critical/Major được xác nhận `RESOLVED`. | [ ] | Backtrack về đúng tầng gây lỗi để xử lý triệt để. |
| `[QG7-CRIT-4]` | 100% tư liệu hình ảnh và âm thanh đã được xác minh bản quyền hoặc giấy phép hợp lệ. | Bảng kiểm tra bản quyền chi tiết kèm chứng từ/nguồn mở. | [ ] | Loại bỏ tư liệu rủi ro bản quyền, thay bằng ảnh PD/CC0. |
| `[QG7-CRIT-5]` | **🔴 HUMAN GATE 2 (D-053):** Sau khi QG-7 đạt PASS, Owner trực tiếp xem xét Gói Tiền kỳ và ký duyệt. | Khối chữ ký phê duyệt `HG-2` của Owner trong báo cáo. | [ ] | **DỪNG QUY TRÌNH; CHỜ OWNER DUYỆT TRƯỚC KHI THU ÂM/DỰNG.** |

---

### Cổng QG-8: Kiểm định Bản dựng Cuối & Xuất bản (Final QC) — 🔴 HUMAN GATE 3
- **Tầng sở hữu:** Tầng 8 (Quy trình 3: Sản xuất & Kiểm định).
- **Hồ sơ đầu vào:** Video hoàn chỉnh (`produce/final_render.mp4`) + `Publish-Pack.md`.
- **Hồ sơ đầu ra:** `08_FINAL_QC.md` và gói phát hành sẵn sàng công chiếu.

| Mã kiểm tra | Nội dung kiểm định | Bằng chứng xác minh bắt buộc | Pass/Fail | Hành động khi Fail |
| :--- | :--- | :--- | :---: | :--- |
| `[QG8-CRIT-1]` | Video render chuẩn xác, không drop frame, không lỗi chuyển cảnh, đúng tỷ lệ khung hình chuẩn. | Báo cáo kiểm định kỹ thuật render từ công cụ dựng. | [ ] | Dựng lại bản sửa lỗi kỹ thuật hình ảnh. |
| `[QG8-CRIT-2]` | Phụ đề chính xác từng từ, không che lấp chi tiết quan trọng, nằm 100% trong Vùng an toàn (Safe Zone). | Kiểm tra hiển thị phụ đề trên khung hình tham chiếu. | [ ] | Căn chỉnh lại vị trí và ngắt dòng phụ đề. |
| `[QG8-CRIT-3]` | Âm thanh đạt chuẩn mastering: Master -14 LUFS (±1.0), True Peak $\le$ -1.0 dBFS, cân bằng 4 lớp âm thanh. | Báo cáo đo kiểm loudness từ công cụ phân tích âm thanh. | [ ] | Master lại bản âm thanh đạt chuẩn phát hành. |
| `[QG8-CRIT-4]` | Gói xuất bản đầy đủ: Tiêu đề, mô tả có nguồn tham khảo, bình luận ghim minh bạch nguồn, thumbnail chuẩn. | Tệp `Publish-Pack.md` hoàn chỉnh theo quy chuẩn ngách. | [ ] | Hoàn thiện các thành tố siêu dữ liệu xuất bản. |
| `[QG8-CRIT-5]` | **🔴 HUMAN GATE 3:** Owner nghiệm thu bản dựng cuối trên điện thoại thật và ký lệnh phát hành công khai. | Lệnh phê duyệt xuất bản chính thức của Owner. | [ ] | **DỪNG XUẤT BẢN; CHỈ ĐĂNG KHI CÓ PHÊ DUYỆT CỦA OWNER.** |

---

## 3. Ma trận Tổng hợp Cổng, Trách nhiệm & Điểm Dừng Cứng

| Cổng | Tên cổng kiểm định | Quy trình | Trách nhiệm chính | Cổng cứng Owner | Hành vi bắt buộc khi BLOCKED |
| :---: | :--- | :---: | :--- | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | Tầng 0 | Biên tập viên / Niche Lead | — | Loại bỏ đề tài khỏi danh mục sản xuất. |
| **QG-1** | Định hướng Biên tập | Quy trình 1 | Biên tập viên chính | — | Định nghĩa lại câu hỏi trọng tâm & ranh giới In/Out Scope. |
| **QG-2** | Sổ Bằng chứng & Hồ sơ Nguồn | Quy trình 1 | Chuyên viên Nghiên cứu | — | Bổ sung nguồn sơ cấp lưu trữ hoặc hạ bậc Fact xuống Hypo/Unverified. |
| **QG-3** | Bản Thiết kế Đạo diễn | Quy trình 2 | Giám đốc Sáng tạo / Đạo diễn | 🔴 **HG-1** | Làm lại thiết kế cảm xúc và nhịp thở; cấm viết thoại khi chưa duyệt. |
| **QG-4** | Cấu trúc Chuyện kể | Quy trình 2 | Nhà biên kịch / Cấu trúc | — | Tái cấu trúc lại nhịp và thứ tự chuyển động tâm lý của Beat Sheet. |
| **QG-5** | Kịch bản Hoàn chỉnh | Quy trình 2 | Biên kịch thoại / Giọng đọc | — | Viết lại kịch bản; nén chữ Pass C; cấm suy diễn tâm lý nhân vật. |
| **QG-6** | Phân cảnh Hình & Âm | Quy trình 2 | Đạo diễn Hình ảnh & Âm thanh | — | Điều chỉnh storyboard; loại bỏ ảnh sai quy chuẩn Visual Integrity. |
| **QG-7** | Phản biện Độc lập 5 Vai | Quy trình 3 | Hội đồng Phản biện (5 vai) | 🔴 **HG-2 (sau QG-7)** | Backtrack về đúng tầng gốc; chỉ trình Owner duyệt HG-2 khi QG-7 PASS. |
| **QG-8** | Kiểm định Bản dựng Cuối | Quy trình 3 | Quản đốc Kỹ thuật & QA | 🔴 **HG-3** | Render lại bản khắc phục lỗi; cấm phát hành công khai nếu thiếu lệnh duyệt. |
