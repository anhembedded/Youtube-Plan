# Quy trình làm video của AMN-8 (Objects of Asia)

| Trường | Giá trị |
| :--- | :--- |
| **Phiên bản** | 3.1 (Owner duyệt, [D-133](../../../Decisions/D-133_amn8-every-video-has-a-photo-set.md), 2026-11-17) |
| **Trạng thái** | **Chính thức (Official)** · Cơ sở tiền đề: [D-026](../../../Decisions/D-026_amn8-video-workflow.md), [D-129](../../../Decisions/D-129_amn8-video-workflow-3-and-batch-touchpoints.md) |
| **Phạm vi áp dụng** | Toàn bộ video thuộc ngách AMN-8 (cả video ngắn Shorts dọc 9:16 và video dài ngang 16:9, [D-104](../../../Decisions/D-104_amn8-one-long-video-southern-tour-16x9.md), [D-127](../../../Decisions/D-127_harmonize-video-production-process-rules.md)) |
| **Hồ sơ chính thức** | [`../Channel/README.md`](../Channel/README.md) (`CH-1`..`CH-17`), [`../Channel/Editorial-and-Trust.md`](../Channel/Editorial-and-Trust.md), [`../pack.json`](../pack.json) |

---

## 1. Phân vai & Các cổng kiểm duyệt (Human Gates)

| Vai trò | Trách nhiệm chính | Điểm dừng bắt buộc (Human Gates) |
| :--- | :--- | :--- |
| **Owner** | Duyệt hiện vật, duyệt kịch bản, tạo/thu giọng, duyệt Storyboard, xem nghiệm thu trên điện thoại, xuất bản công khai | 🔴 **Gate 1:** Duyệt kịch bản song ngữ<br>🔴 **Gate 2:** Duyệt Storyboard tĩnh trước khi thu giọng<br>🔴 **Gate 3:** Nghiệm thu trên điện thoại trước khi đăng |
| **Trợ lý** | Lập brief, nghiên cứu dữ kiện có nguồn, soạn kịch bản song ngữ, tải tư liệu CC0/PD, tạo bản đồ theo D-022/[D-128](../../../Decisions/D-128_map-generation-assistant-boundary.md), soạn `scenes.json`, dựng bằng `vidkit`, đo kiểm, lập Publish-Pack | 🟢 Tự chủ thực thi trong phạm vi đã phê duyệt; dừng lại và báo cáo phương án trước mọi quyết định thuộc thẩm quyền của owner |

### Phương thức gom 3 cụm làm việc tập trung ([D-129](../../../Decisions/D-129_amn8-video-workflow-3-and-batch-touchpoints.md))
Nhằm tối ưu hóa thời gian solo 14h/tuần của owner ([Clarify C3](../../../Project-Management/Initiation-phase/Clarify/Clarify.md)) và giảm thời gian chờ ([KPI-7](../../../Project-Management/Initiation-phase/Clarify/Clarify.md)), các điểm dừng tương tác được gom lại thành 3 cụm tập trung:
- **Cụm 1: Kịch bản & Khung hình sơ bộ (~20–30 phút):** Trợ lý chuẩn bị dữ kiện + kịch bản + Storyboard sơ bộ. Owner đọc to kịch bản, duyệt kịch bản (**Gate 1**) và xem nhanh Storyboard (**Gate 2 sơ bộ**).
- **Cụm 2: Giọng đọc & Âm thanh (~15–25 phút):** Trợ lý lập sẵn kịch bản phân đoạn giọng + preset nhạc nền BGM/SFX. Owner thu âm/tạo giọng đọc và xác nhận gói âm thanh.
- **Cụm 3: Nghiệm thu điện thoại & Xuất bản (~15–20 phút):** Trợ lý dựng video bằng `vidkit`, tự đo kiểm âm lượng −14 LUFS, soạn sẵn `Publish-Pack.md`. Owner xem nghiệm thu trên điện thoại (**Gate 3**), đăng video và gửi số phút thực tế làm việc.

---

## 2. Bảy giai đoạn sản xuất (Workflow Stages)

```mermaid
flowchart TD
    G1["1. Chọn từ kho & Mở sổ giờ"] --> G2["2. Brief & Dữ kiện có nguồn"]
    G2 --> G3["3. Kịch bản song ngữ & Rà soát"]
    G3 --> Gate1{"🔴 Gate 1: Owner duyệt kịch bản"}
    Gate1 --> G4["4. Tư liệu, Bản đồ & Storyboard"]
    G4 --> Gate2{"🔴 Gate 2: Owner duyệt Storyboard (D-119)"}
    Gate2 --> G5["5. Giọng đọc, Phụ đề & Âm thanh"]
    G5 --> G6["6. Dựng bằng vidkit & Tự đo kiểm"]
    G6 --> G7["7. Bộ ảnh, Publish-Pack & Nghiệm thu"]
    G7 --> Gate3{"🔴 Gate 3: Owner nghiệm thu điện thoại"}
    Gate3 --> Post["Đăng video & Ghi nhận kết quả"]
```

### Giai đoạn 1: Chọn hiện vật & Mở sổ giờ
1. **Kiểm kho ứng viên trước ([`Research/Object-Pool/`](../Research/Object-Pool/README.md)):** Luôn tra cứu kho trước khi tìm kiếm mới (tránh trùng lặp, đảm bảo đa dạng `R-16`). Khi mở dự án video, đánh dấu ngay `Đã dùng (Video nn)` trong bảng kho.
2. **Khởi tạo sổ giờ:** Tạo file `Results.md` của video với bảng giờ thực tế của owner (KPI-7, [D-032](../../../Decisions/D-032_amn8-second-pilot-timed.md)). Hỏi và ghi số phút thật của owner sau mỗi cổng phê duyệt; không ghi ước tính.

### Giai đoạn 2: Brief & Nghiên cứu dữ kiện
1. **Soạn `Pilot-Brief.md`:** Tách bạch yêu cầu chung kênh (`§1.1`: `CH-6`..`CH-17`, `AX-1`..`AX-12`) và yêu cầu riêng của video (`§1.2`). Truy vết mọi mục tiêu `O-n`, tiêu chí `AC-n` và rủi ro `R-n`. Xác định **Một Insight trung tâm** trong 1 câu (D-035).
2. **Bảng dữ kiện `F-n`:** Mỗi dữ kiện có nguồn chính cấp 1 được lưu bản scan/văn bản tại `Docs/Evidence/SRC-nnn.txt`. Không có câu thoại nào thiếu nguồn.
3. **Lớp diễn giải biên tập ([D-063](../../../Decisions/D-063_amn8-editorial-interpretation-layer-and-manifesto.md)):** Soạn mục 1b của kịch bản (`EI-1` đến `EI-6`). Không bịa ra hai phe đối lập để tạo kịch tính; ranh giới bằng chứng `EI-4` khớp bảng dữ kiện.
4. **Định dạng so sánh ([D-064](../../../Decisions/D-064_amn8-artifact-showdown-format-trial.md), `CH-14`):** Nếu làm video dạng đối chiếu 2–3 hiện vật cùng thời, áp dụng 6 tiêu chí `SH-1`..`SH-6` (không xếp hạng hay phán xét thay người xem).

### Giai đoạn 3: Kịch bản song ngữ & Rà soát độc lập

#### 5. Hai bản ngôn ngữ: tiếng Anh và tiếng Việt (D-048)
1. **Ngôn ngữ nguồn ([D-127](../../../Decisions/D-127_harmonize-video-production-process-rules.md)):** Khai báo `source_lang` trong `project.json` (`en` hoặc `vi`). Viết kịch bản bằng ngôn ngữ nguồn trước, viết cho tai nghe (`CH-8`, [D-055](../../../Decisions/D-055_amn8-voice-first-narration-and-owner-read-aloud.md)). Áp dụng Lưỡi dao biên tập `CH-7` ([D-036](../../../Decisions/D-036_editorial-razor-and-positioning-c.md)): tối đa ~40 từ/ý/cảnh, cắt bỏ dữ kiện rườm rà không phục vụ Insight.
2. **Văn phong người kể & Ý tưởng triết học ([D-102](../../../Decisions/D-102_amn8-narrator-guide-no-added-facts.md), [D-118](../../../Decisions/D-118_amn8-literary-voice-central-idea.md)):** Người kể là người dẫn đường kiềm chế qua lịch sử (`CH-16`), có một ý tưởng triết học trung tâm (`CH-17`), không thêm dữ kiện ngoài nguồn, hình ảnh văn chương xuất phát từ chính hiện vật.
3. **Bản chuyển thể ngôn ngữ thứ hai ([D-048](../../../Decisions/D-048_amn8-vietnamese-track-tiktok.md), [D-053](../../../Decisions/D-053_amn8-script-stage-vi-review-facts-comment.md)):** Soạn bản chuyển thể theo ý của từng cảnh chứ không dịch từng câu; lập Bảng tên riêng và thuật ngữ có căn cứ nguồn.
4. **Rà soát máy & Rà soát độc lập ([D-053](../../../Decisions/D-053_amn8-script-stage-vi-review-facts-comment.md), [D-127](../../../Decisions/D-127_harmonize-video-production-process-rules.md)):** Chạy `check_narration.py` rà soát nhịp đọc; phiên trợ lý độc lập rà soát qua 2 lăng kính (dữ kiện/chính sách và trải nghiệm người xem). Mọi từ sửa đổi đều phải truy vết lại `F-n` ([CS-008](../../../Case-Studies/CS-008_reviewed-version-differs-from-sent-version.md)).
5. **Owner đọc to & Phê duyệt:** Owner đọc to cả hai bản; trợ lý sửa các câu vấp. 🔴 **Owner duyệt kịch bản (Gate 1).**

### Giai đoạn 4: Tư liệu hình ảnh, Bản đồ & Cổng Storyboard
1. **Khung tư liệu 3 tầng ([D-047](../../../Decisions/D-047_search-supplemental-assets-after-script-approval.md), [D-113](../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md)):**
   - Tầng 1 (Hiện vật chính): Bắt buộc `CC0`/`Public Domain`, nguồn gốc trước 1970 (`CH-6`, `R-15`).
   - Tầng 2 (Đối chứng): Hiện vật cùng thời/so sánh, `CC0`/PD.
   - Tầng 3 (Bối cảnh B-Roll): Ảnh tư liệu, tranh sinh hoạt, bản đồ từ bảo tàng mở; trợ lý chủ động tải về phục vụ nhịp hình, ghi nguồn rõ ràng trên hình (`AX-8`).
   - 🔴 **Hàng rào đỏ bản quyền:** Bất kỳ tư liệu nào có bản quyền giữ toàn phần hoặc chưa rõ pháp lý bắt buộc dừng lại xin ý kiến owner kèm các phương án thay thế hợp pháp.
2. **Bản đồ địa lý ([D-022](../../../Decisions/D-022_map-from-natural-earth.md), [D-128](../../../Decisions/D-128_map-generation-assistant-boundary.md)):** Trợ lý được dùng công cụ nội bộ (`maps.py`, `MapPlate`) dựng bản đồ từ dữ liệu Natural Earth; tuyệt đối không vẽ đường biên tranh chấp, không chạm tới vùng biển Hoàng Sa/Trường Sa; ưu tiên độ tương phản cao và đường bờ biển dễ nhận diện.
3. **Chữ trên màn hình ([D-121](../../../Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md)):** Chữ chú thích và tiêu đề là chữ trơn, nhỏ (`size ≈ 44`), không dùng hộp nền bo tròn hay thẻ nhãn nổi (`FX-07`, `FX-09`).
4. **Cổng Storyboard tĩnh ([D-119](../../../Decisions/D-119_vidkit-storyboard-preview-gate-before-full-render.md)):** Soạn `scenes.json`; xuất bộ Storyboard 1 khung/cảnh (`python3 -m vidkit video-frame <project> --all`). 🔴 **Owner duyệt bố cục, góc máy và vùng an toàn chữ trên Storyboard (Gate 2).**

### Giai đoạn 5: Giọng đọc, Phụ đề & Thiết kế âm thanh
1. **Giọng đọc:** Giọng Nichalia Schwartz, Eleven v4 ([D-025](../../../Decisions/D-025_amn8-pilot-voice-nichalia-schwartz.md)), hoặc owner tự thu âm ([D-045](../../../Decisions/D-045_amn11-owner-records-own-voice.md), [D-107](../../../Decisions/D-107_amn8-southern-tour-owner-voice-text.md)).
2. **Phụ đề SRT:** Sinh bằng `python3 -m vidkit video-subtitles <project>`. Chữ khớp từng lời kịch bản; thời điểm khóa theo khoảng lặng âm thanh ([D-028](../../../Decisions/D-028_store-videos-and-assistant-final-edit.md)).
3. **Thiết kế âm thanh & Nhạc nền ([D-117](../../../Decisions/D-117_amn8-southern-tour-background-music-required.md)):** Mọi video có nhạc nền xuyên suốt từ `Docs/Resources/Audio/BGM/` (tránh nhạc phương Đông sáo mòn); hiệu ứng tiếng động từ kho chuẩn `Docs/Resources/Audio/SFX/` (`CH-11`, [D-039](../../../Decisions/D-039_sound-effects-synthesised.md)); kết thúc bằng thẻ kết đi kèm `SFX-05` rồi `SFX-07` (`'linger'`).

### Giai đoạn 6: Dựng bản cuối với `vidkit` & Tự đo kiểm
1. **Lệnh dựng cục bộ ([D-056](../../../Decisions/D-056_amn8-local-build-no-video-in-git.md), [D-080](../../../Decisions/D-080_vidkit-produce-folder-and-project-ids.md)):**
   ```bash
   python3 -m vidkit video-make <thư mục dự án VP-nnn>
   ```
2. **Quy chuẩn kỹ thuật:** Chuẩn hoá âm lượng hai lượt tới −14 LUFS / −1.5 dBTP; hệ màu BT.709; không mang siêu dữ liệu C2PA (`grep -c -a c2pa` = 0, [D-033](../../../Decisions/D-033_trust-signals-and-c2pa.md)). File video `.mp4` lưu ngoài Git trong thư mục `build/`; khóa phiên bản kiểm tra bằng file `build-manifest.json`.
3. **Tự đo kiểm ([D-127](../../../Decisions/D-127_harmonize-video-production-process-rules.md)):** Chạy bộ đo kiểm bản dựng, đối chiếu bảng rubric và lưu kết quả vào `Results.md`.

### Giai đoạn 7: Nghiệm thu trên điện thoại & Gói xuất bản
1. **Tạo `Publish-Pack.md`:** Soạn thảo từ mẫu `.agents/templates/publish-pack.md` gồm Tiêu đề, Mô tả với Khối minh bạch `CH-9`, Tags, và Bình luận ghim 2 đoạn (Đoạn 1 câu hỏi tương tác `CH-12`; Đoạn 2 bình luận nguồn dữ kiện `F-n`, [D-053](../../../Decisions/D-053_amn8-script-stage-vi-review-facts-comment.md)).
2. **Khai báo giọng đọc ([D-127](../../../Decisions/D-127_harmonize-video-production-process-rules.md)):** Ghi `"Narration: AI voice"` / `"Giọng đọc: AI"` khi dùng AI; không ghi nhãn AI khi owner tự đọc giọng.
2b. **Bộ ảnh đi kèm ([D-133](../../../Decisions/D-133_amn8-every-video-has-a-photo-set.md)):** mỗi video có một bộ ảnh theo từng ngôn ngữ được đăng: ảnh 01 là cả hiện vật phủ kín khung, chỉ ghi tên tác phẩm (không câu hook); ảnh 02 là thẻ hồ sơ bảo tàng từ `Facts.md`; các ảnh sau là khung cắt từ ảnh bảo tàng, đánh số theo chiều mắt đọc hiện vật, tối đa 35 ảnh; chú thích chỉ từ dữ kiện có nguồn. Đăng ký `VA-nn` trong sổ tài nguyên, thư mục có README (ghi ảnh đã xem), và mục bài đăng ảnh trong `Publish-Pack.md`.
3. **Nền tảng xuất bản:** Bản tiếng Anh đăng YouTube Shorts và Facebook Reels ([D-046](../../../Decisions/D-046_drop-tiktok-from-validation.md)); Bản tiếng Việt đăng TikTok ([D-048](../../../Decisions/D-048_amn8-vietnamese-track-tiktok.md)).
4. 🔴 **Nghiệm thu trên điện thoại (Gate 3):** Trợ lý gửi file qua chat; owner xem bản dựng trên điện thoại. Đạt hết mới đăng công khai.
5. **Ghi số đo:** Điền số giờ thật của owner vào `Results.md`. Sau 7 ngày, đọc số liệu phân tích kênh đối chiếu các chỉ số KPI.

---

## 3. Bản sắc kênh AMN-8 (Objects of Asia)

- **Định vị cốt lõi:** *"A new way of seeing"* ([D-036](../../../Decisions/D-036_editorial-razor-and-positioning-c.md)) — Giúp người xem học cách đọc các tầng ý nghĩa ẩn sâu dưới hiện vật cổ.
- **Thời lượng chuẩn ([D-114](../../../Decisions/D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md)):** Video ngắn Shorts khoảng 2 phút; Video dài 16:9 khoảng 8 đến 15 phút.
- **Năm dấu hiệu tin cậy (`CH-9`, [D-033](../../../Decisions/D-033_trust-signals-and-c2pa.md)):** (1) Giây 0–3 ghi ảnh bảo tàng thật góc trên; (2) Thẻ kết hiện vật 3–4 giây cuối (`FX-21`); (3) Khối minh bạch đầu mô tả; (4) Bình luận ghim có nguồn và đường báo lỗi; (5) Giới thiệu kênh mục "How we make these videos".

---

## 4. Các bài học thực tế đã thành quy tắc cốt lõi

1. **Khung hình & Tọa độ:** Video dọc ghi rõ "rộng 1080, cao 1920" (tránh đọc nhầm). Điểm tập trung khung cận đặt tại `y = 860`, phụ đề ở `y = 1335..1460` ([D-029](../../../Decisions/D-029_subtitles-lower-focal-point-higher.md)).
2. **Không che mặt tượng thờ ([CS-007](../../../Case-Studies/CS-007_visual-rule-checked-only-by-eye.md)):** Tuyệt đối không để chữ hoặc đồ họa đè lên gương mặt tượng thờ ở bất kỳ khung hình nào; khai báo vùng bảo vệ mặt và chạy kiểm tra tự động.
3. **Bản đồ an toàn ([D-022](../../../Decisions/D-022_map-from-natural-earth.md), [D-128](../../../Decisions/D-128_map-generation-assistant-boundary.md)):** Không vẽ đường biên giới tranh chấp; không chạm tới Hoàng Sa, Trường Sa; tương phản đất/biển rõ ràng (`#303942` / `#0e1218`).
4. **Đệm dọc studio (`pad_studio()`):** Đệm nền ảnh hiện vật đủ rộng để khung cắt không ép hiện vật chạm sát dải phụ đề.
5. **Âm thanh kết thúc (`SFX-07`):** Luôn dùng `SFX-07` (`'linger'`) ở 4 giây cuối của thẻ kết tạo dư âm sâu lắng, hoài niệm.
6. **Lia máy quay đều ([D-125](../../../Decisions/D-125_vidkit-camera-ease-linear-for-long-pans.md)):** Các cú lia dài trên cuộn tranh đi với tốc độ đều (`ease: linear`), không khựng lại ở từng mốc.
7. **Sa bàn động ([D-115](../../../Decisions/D-115_vidkit-fx18-moving-tracks-on-charts.md)):** Chuyển động đường tàu/vệt đạn trên bản đồ in được tạo chuyển động trực tiếp bằng FX-18, không vẽ hình đồ họa thay thế.
8. **Nhìn ảnh thật trước khi viết cảnh:** Bắt buộc mở file ảnh đối chiếu mô tả sổ tài nguyên trước khi soạn kịch bản phân cảnh (tránh nhầm lẫn tài nguyên).

---

## 5. Lịch sử phiên bản

| Phiên bản | Ngày | Căn cứ phê duyệt | Nội dung thay đổi chính |
| :--- | :--- | :--- | :--- |
| **3.1** | 2026-11-17 | [D-133](../../../Decisions/D-133_amn8-every-video-has-a-photo-set.md) | Thêm bộ ảnh đi kèm mỗi video vào giai đoạn 7 (có video và có hình) |
| **3.0** | 2026-11-16 | [D-129](../../../Decisions/D-129_amn8-video-workflow-3-and-batch-touchpoints.md) | Nâng cấp toàn diện lên `vidkit`: tích hợp video dài 16:9 (D-104, D-114), nguồn tiếng Việt (D-107, D-127), nhạc nền bắt buộc (D-117), văn phong văn học (D-118), Cổng Storyboard tĩnh (D-119), chữ trơn không hộp (D-121), ranh giới bản đồ (D-128), bảng rà soát độc lập (D-127); cấu trúc lại 7 giai đoạn logic; áp dụng mô thức gom 3 cụm tương tác (EPIC-015H) |
| **2.3** | 2026-11-16 | D-121, [D-128](../../../Decisions/D-128_map-generation-assistant-boundary.md) | Chữ trơn nhỏ không hộp; thống nhất ranh giới tạo bản đồ của trợ lý |
| **2.2** | 2026-11-11 | D-055 | Lời kể viết cho tai, câu chuyển ý, owner đọc to kịch bản |
| **2.1** | 2026-11-11 | D-047 | Tìm tư liệu đối chứng CC0/PD sau khi duyệt kịch bản; thêm SFX-06, chuẩn bản đồ |
| **2.0** | 2026-11-07 | D-036 | Định vị "A new way of seeing" và Lưỡi dao biên tập |
| **1.0** | 2026-11-06 | D-026 | Quy trình gốc được owner phê duyệt làm theo video thử 01 |
