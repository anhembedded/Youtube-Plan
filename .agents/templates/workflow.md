---
description: Khung mẫu quy trình sản xuất video cho một ngách nội dung (Docs/Niches/<niche>/Workflow/Video-Workflow.md), quy định phân vai, các cổng kiểm soát, các bước từ ý tưởng đến xuất bản và bài học vận hành.
---

# Quy trình làm video của {Tên Ngách / Niche ID}

| Trường | Giá trị |
| :--- | :--- |
| **Phiên bản** | {Version 1.0 (YYYY-MM-DD)} |
| **Trạng thái** | {Dự thảo / Owner duyệt (D-nnn)} |
| **Phạm vi áp dụng** | Toàn bộ video thuộc ngách {Niche ID} (cả video ngắn Shorts và video dài 16:9, {D-127}) |
| **Hồ sơ kênh & Bản sắc** | `{link to ../Channel/README.md}`, `{link to ../Channel/Editorial-and-Trust.md}`, `{link to ../pack.json}` |

---

## 1. Phân vai & Các cổng kiểm duyệt

| Vai trò | Trách nhiệm chính | Điểm dừng bắt buộc |
| :--- | :--- | :--- |
| **Owner** | Duyệt đề tài, duyệt kịch bản, thu âm/tạo giọng, duyệt Storyboard, xem nghiệm thu trên điện thoại, xuất bản công khai | 🔴 Duyệt kịch bản; Duyệt Storyboard tĩnh; Nghiệm thu bản cuối trước khi đăng |
| **Trợ lý** | Lập brief, tổng hợp dữ kiện, soạn kịch bản song ngữ, tải tư liệu CC0/PD, lập bản đồ nội bộ, soạn `scenes.json`, dựng bằng `vidkit`, làm phụ đề, đo kiểm và lập Publish-Pack | 🟢 Tự chủ thực thi trong phạm vi đã duyệt; dừng lại trước mọi quyết định vượt thẩm quyền |

---

## 2. Các giai đoạn sản xuất (Workflow Stages)

```mermaid
flowchart TD
    G1["1. Chọn đề tài & Mở sổ giờ"] --> G2["2. Brief & Dữ kiện có nguồn"]
    G2 --> G3["3. Kịch bản song ngữ & Rà soát"]
    G3 --> Gate1{"🔴 Gate 1: Owner duyệt kịch bản"}
    Gate1 --> G4["4. Tư liệu, Bản đồ & Storyboard"]
    G4 --> Gate2{"🔴 Gate 2: Owner duyệt Storyboard"}
    Gate2 --> G5["5. Giọng đọc, Phụ đề & Âm thanh"]
    G5 --> G6["6. Dựng bằng vidkit & Đo kiểm"]
    G6 --> G7["7. Publish-Pack & Nghiệm thu"]
    G7 --> Gate3{"🔴 Gate 3: Owner nghiệm thu trên điện thoại"}
    Gate3 --> Post["Đăng video & Ghi nhận kết quả"]
```

### Giai đoạn 1: Chọn đề tài & Khởi tạo dự án
1. Chọn đề tài từ kho ứng viên của ngách (`Research/Object-Pool/` hoặc tương đương). Đánh dấu trạng thái đề tài đã chọn.
2. Khởi tạo file `Results.md` của video với bảng theo dõi thời gian của owner (KPI-7, {D-032}). Cập nhật mục `## Resume` ở mỗi phiên làm việc.

### Giai đoạn 2: Brief & Dữ kiện có nguồn
1. Soạn thảo `Pilot-Brief.md` theo mẫu chung `.agents/templates/pilot-brief.md`: tách bạch yêu cầu chung của kênh và yêu cầu riêng của video; truy vết mục tiêu dự án (`O-n`, `AC-n`, `R-n`); xác định **Ý tưởng cốt lõi (Insight)**.
2. Tổng hợp bảng dữ kiện `F-n`: mỗi dữ kiện có 1 nguồn lưu trữ chính thức tại `Docs/Evidence/SRC-nnn.txt`.
3. Soạn thảo lớp Diễn giải biên tập (`EI-1` đến `EI-6`, {D-063}).

### Giai đoạn 3: Kịch bản song ngữ & Rà soát độc lập
1. Khai báo ngôn ngữ nguồn trong dự án (`source_lang: "en"` hoặc `"vi"`, {D-127}). Soạn kịch bản bản nguồn trước, viết cho tai nghe với nhịp điệu sinh động, áp dụng Lưỡi dao biên tập `CH-7` (cắt bỏ dữ kiện dư thừa, tối đa ~40 từ/ý).
2. Soạn bản chuyển thể ngôn ngữ thứ hai (viết lại, không dịch từng chữ).
3. **Rà soát độc lập ({D-053}, {D-127}):** Phiên trợ lý riêng biệt kiểm tra qua 2 lăng kính (dữ kiện/chính sách và trải nghiệm người xem).
4. **Owner đọc to & phê duyệt:** Owner đọc to cả hai bản để phát hiện câu vấp; trợ lý sửa và ghi nhận vào sổ. 🔴 **Owner duyệt kịch bản.**

### Giai đoạn 4: Tư liệu hình ảnh, Bản đồ & Cổng Storyboard
1. Áp dụng khung tư liệu hình ảnh 3 tầng ({D-047}, {D-113}): Tier 1 hiện vật chính CC0/PD; Tier 2 đối chứng; Tier 3 bối cảnh B-Roll CC0/PD tự động tải. Bất kỳ tư liệu nào có bản quyền phải dừng lại xin ý kiến owner.
2. Bản đồ địa lý tạo bằng công cụ nội bộ tuân thủ nghiêm ngặt {D-022} và {D-126}.
3. Soạn thảo `scenes.json` theo tài liệu `tools/vidkit/docs/USAGE.md`.
4. **Cổng Storyboard tĩnh ({D-119}):** Xuất ảnh xem trước từng cảnh (`python3 -m vidkit video-frame <project> --all`). 🔴 **Owner duyệt bố cục, góc máy, vùng an toàn chữ trên Storyboard.**

### Giai đoạn 5: Giọng đọc, Phụ đề & Thiết kế âm thanh
1. Tạo giọng đọc theo hồ sơ của ngách ({D-025} hoặc owner tự thu {D-045}).
2. Sinh file phụ đề SRT tự động: `python3 -m vidkit video-subtitles <project>`.
3. Bố trí nhạc nền (`BGM`) và hiệu ứng âm thanh (`SFX`) theo bảng quy chuẩn ngách.

### Giai đoạn 6: Dựng bản cuối cục bộ với `vidkit` & Đo kiểm
1. Chạy lệnh dựng: `python3 -m vidkit video-make <project>`.
2. Kiểm tra các tiêu chuẩn kỹ thuật: âm lượng chuẩn hoá hai lượt tới −14 LUFS / −1.5 dBTP, hệ màu BT.709, độ phân giải 1080×1920 (dọc) hoặc 1920×1080 (ngang), không mang siêu dữ liệu C2PA ({D-033}). File video `.mp4` lưu ngoài Git ({D-056}), khóa phiên bản bằng `build-manifest.json`.
3. Chạy công cụ tự kiểm tra và ghi kết quả vào `Results.md` ({D-127}).

### Giai đoạn 7: Nghiệm thu trên điện thoại & Gói xuất bản
1. Soạn thảo `Publish-Pack.md` từ `.agents/templates/publish-pack.md`: Tiêu đề, Mô tả có khối minh bạch `CH-9`, Tags, Bình luận ghim 2 đoạn (câu hỏi tương tác và bình luận nguồn dữ kiện {D-053}).
2. Nền tảng: Bản tiếng Anh đăng YouTube Shorts và Facebook Reels ({D-046}); Bản tiếng Việt đăng TikTok ({D-048}).
3. 🔴 **Owner nghiệm thu trên điện thoại và thực hiện đăng tải.**
4. Ghi nhận thời gian thật của owner, chi phí và số lượt sửa vào `Results.md` (KPI-7). Đọc số liệu phân tích sau 7 ngày.

---

## 3. Lịch sử phiên bản

| Phiên bản | Ngày | Căn cứ | Nội dung thay đổi |
| :--- | :--- | :--- | :--- |
| 1.0 | {YYYY-MM-DD} | {D-nnn} | Khởi tạo quy trình chuẩn hóa cho ngách |
