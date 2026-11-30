---
description: The copy-paste publishing sheet for one video across YouTube Shorts, TikTok and Facebook Reels (Docs/Niches/<niche>/Videos/<topic>-<year>/Publish-Pack.md), created as soon as the final cut is rendered so the owner only needs to open this single file to upload and publish. Enforces Audience Experience (AX-1, AX-7, AX-8, AX-9) and platform evidence (SRC-204, SRC-224, D-031, D-033) mechanically via check_docs.py. Copy it, fill every brace, and delete this front matter.
---

# Bản Copy-Paste Đăng Video (Publish Pack) — {video number}: {short title}

| Trường | Giá trị |
| :--- | :--- |
| Video | {niche ID}, video {nn} — {link to S2_facts-and-script.md} |
| Kịch bản gốc | {link to S2_facts-and-script.md} (bản {version}) |
| Quy chuẩn áp dụng | {link to ../../Channel/Platform-Settings.md} (`CH-5`), {link to ../../Channel/Editorial-and-Trust.md} (`CH-9`, `CH-10`) |
| Trạng thái đăng | {Chưa đăng / Đã đăng YouTube, TikTok; chờ Reels / Đã đăng đủ 3 nền tảng} |
| Bước tiếp theo | Owner mở từng mục §1, §2, §3 bên dưới để copy-paste khi đăng; sau khi xong ghi số phút vào {link to Results.md} |

## At a glance — File cần lấy để tải lên & Truy vết Góc nhìn Người xem (`AX` & `SRC`)
| Hạng mục | Giá trị / Đường dẫn file | Căn cứ & Góc nhìn người xem (`AX-n`, `SRC-n`) |
| :--- | :--- | :--- |
| **File video cuối (`.mkv`)** | `{final/file.mkv}` | 1080×1920, H.264, BT.709, ≈ −14 LUFS, không C2PA (`grep -c -a c2pa` = 0, `D-033`) |
| **File phụ đề (`.srt`)** | `{build/<name>.srt (Long) hoặc build/<name>_CC_youtube.srt (Short)}` | Giúp người xem tắt tiếng hoặc nghe tên riêng không quen vẫn hiểu 100% (`AX-10`, `SRC-206`) |
| **Ảnh bìa 9:16 (`.jpg`)** | `{images/VA-nn_thumbnail.jpg hoặc khung mở đầu}` | Tạo khoảng trống tò mò ở giây 0–2 (`AX-1`, `SRC-204`), chữ không đè vùng mặt (`CS-007`) |
| **Quy tắc chống quên `AX` trên điện thoại** | Kiểm cơ học bởi `check_docs.py` | 1. **Title (`AX-1`, `AX-7`, `SRC-204`):** Hiển thị trọn ý cốt lõi trước mốc bị cắt (~50–60 ký tự trên điện thoại).<br>2. **Caption TikTok/Reels (`AX-1`, `AX-8`, `D-029`):** Dòng 1 bắt buộc **≤ 90 ký tự** để người xem đọc trọn vẹn mà không cần bấm `...more` (tránh bung hộp chữ che mất nửa dưới video và phụ đề `y = 1460`); phần nguồn và `"Narration: AI voice"` tách xuống dưới sau 1 dòng trống.<br>3. **Pinned Comment (`AX-9`, `AX-8`, `D-033`):** Bắt buộc tách **2 đoạn riêng biệt** (Đoạn 1 là câu hỏi tương tác kết thúc bằng dấu `?` để người xem trả lời ngay cho `AX-9`; cách 1 dòng trống mới đến Đoạn 2 ghi nguồn và lời mời sửa lỗi cho `AX-8`).<br>4. **Tags YouTube (`SRC-204`):** Chỉ điền các từ dễ gõ sai chính tả hoặc tên riêng không dấu theo đúng hướng dẫn của YouTube (`SRC-204`). |

---

## 0. Bảng đối chiếu nội bộ cho bình luận nguồn (`D-053`, `AX-8`, `CH-9` — KHÔNG copy mã `F-n` / `SRC-n` để đăng)
*Lưu ý: Đoạn 2 của mỗi bình luận ghim (`§1.5`, `§2.3`, `§3.3`) là phần copy-paste gửi người xem — luôn viết **tên đầy đủ của kho lưu trữ, sách, bài viết, tác giả, năm và mã hiện vật** để người xem tự kiểm được, tuyệt đối **không** đưa mã nội bộ `F-n` / `SRC-n`; đường dẫn (`URL`) đặt ở phần mô tả (`§1.2`), không đặt ở bình luận. Bảng này dùng để truy vết cho `prepublish.py` (`PP-12`, `PP-13`); bản tiếng Việt (`Publish-Pack_vi.md`) có bảng riêng.*
| Dòng trong bình luận | F-n của kịch bản | Tên nguồn đầy đủ & mã nội bộ (`SRC-n`) |
| :--- | :--- | :--- |
| {What the records say: …} | {F-n} | {Tên bảo tàng / sách / bài viết · tác giả · năm (`SRC-n`)} |
| {What we don't know: …} | {F-n hoặc "giới hạn của nguồn"} | {Tên bảo tàng / tài liệu gốc (`SRC-n`)} |

Dữ kiện F-n có nói trong lời đọc mà không vào bình luận: {F-n: lý do, hoặc "không có"}.

---

## 1. YouTube Shorts (`YouTube Studio > Create > Upload videos`)

### 1.1. Title (Tiêu đề — căn cứ `SRC-204`, phục vụ `AX-1` & `AX-7`, copy-paste)
- **Phương án 1 (Nhấn vào `AX-7` — phát hiện/cách nhìn mới, hiển thị tốt trên trang tìm kiếm & trang kênh):**
```text
{Primary YouTube Shorts title <= 70 chars}
```
- **Phương án 2 (Nhấn vào `AX-1` — câu hỏi mở khớp trực tiếp với giây 0–2 trên Shorts Feed):**
```text
{Backup YouTube Shorts title <= 70 chars}
```

### 1.2. Description (Mô tả — ẩn trong ngăn kéo YouTube nên ghi đầy đủ khối minh bạch `D-033` & nguồn cho người xem muốn kiểm chứng `AX-8`, copy-paste)
```text
{1-2 sentence hook/summary}

Image: a real photograph (CC0) of {Object Title}, {Country/Period, Date}, {Museum Name}, {Accession Number}, {Direct Object URL}
Script: researched and edited independently by Objects of Asia (maps and on-screen text made in-house from the sources below).
{Narration: AI voice. (Omit if recorded by owner, D-048, D-127)}
Independent educational project; not affiliated with or endorsed by the museum.

Sources:
1. {Source 1}
2. {Source 2}
Map data: Natural Earth.

#{Tag1} #{Tag2} #{Tag3}
```

### 1.3. Tags (Thẻ từ khóa trong `Show more > Tags` — căn cứ `SRC-204`: chỉ điền từ dễ gõ sai chính tả & tên riêng không dấu, copy-paste)
```text
{misspelled variants, non-diacritic proper nouns, object/place names}
```

### 1.4. Các ô chọn nhanh trong YouTube Studio (`CH-5`)
| Ô cài đặt | Giá trị chọn |
| :--- | :--- |
| **Thumbnail** | Tải file `{images/VA-nn_thumbnail.jpg}` (hoặc chọn khung hình có câu mở đầu) |
| **Playlists** | Để trống (hoặc chọn danh sách phát vùng địa lý khi đã có từ 2 video) |
| **Audience** | **No, it's not made for kids** (`SRC-162`) |
| **Paid promotion** | **Không tích** (`SRC-207`) |
| **Altered content** | **No** (hình ảnh là ảnh chụp bảo tàng thật và đồ họa phẳng; giọng AI đã khai báo ở mô tả và thẻ cuối video, `SRC-192`, `D-018`) |
| **Language and captions certification** | Video language: **English** · Caption certification: **This content has never aired on television in the U.S.** |
| **Category** | **Education** |
| **Shorts remixing** | **Allow video and audio remixing** |
| **Comments** | **On** (Moderation: **Basic**) |
| **Video elements > Subtitles** | Bấm **Add** → **Upload file** → **With timing** → chọn `{clips/VA-nn_subtitles.srt}` (`AX-10`, `SRC-206`) |
| **Visibility** | Đặt **Private** trước → mở điện thoại kiểm tra hình/tiếng/phụ đề → đổi sang **Public** (`C7`) |

### 1.5. Pinned Comment trên YouTube (Tách 2 đoạn: Đoạn 1 hỏi người xem `AX-9` + Đoạn 2 ghi nguồn `AX-8`, copy-paste)
```text
{Short viewer question ending with ?}

Sources: {archive or museum, record ID, date; newspaper, date}.
What the records say: {one line per spoken fact, plain words, no internal IDs}.
What we don't know: {one line on the limit of the sources}.
Spotted an error? Reply here — we correct it and note the change.
```

---

## 2. TikTok (`TikTok Studio / App > Upload`)

### 2.1. Caption / Description (Dòng 1 ≤ 90 ký tự hiển thị trước `...more` để không che phụ đề `y = 1460` [`AX-1`, `D-029`]; Dòng 2 ẩn sau `...more` ghi nguồn [`AX-8`] — copy-paste)
```text
{Single punchy line <= 90 chars that fits before ...more}

Image: real photograph (CC0), {Object Title}, {Museum Name}, {Accession Number}. Research & editorial: Objects of Asia (independent project). Narration: AI voice. #{Tag1} #{Tag2} #museum #arthistory
```

### 2.2. Các ô chọn trên TikTok (`CH-5`)
| Mục cài đặt | Giá trị chọn |
| :--- | :--- |
| **Cover (Ảnh bìa)** | Chọn khung hình đầu có chữ tiêu đề mở đầu (`AX-1`) |
| **AI-generated content (Nhãn nội dung AI)** | **Tắt (Off)** — video dùng ảnh bảo tàng thật, không có hình người/cảnh giả lập giống thật (`SRC-120`, `D-031`); giọng đọc đã ghi rõ `"Narration: AI voice"` trong mô tả và cuối video |
| **Who can watch this video** | **Everyone** (sau khi đã xem thử bản nháp trên điện thoại) |
| **Allow comments / Duet / Stitch** | **Bật (On)** |

### 2.3. Pinned Comment trên TikTok (Tách 2 đoạn: Đoạn 1 cho `AX-9` + Đoạn 2 cho `AX-8`, copy-paste)
```text
{Short viewer question ending with ?}

Sources: {archive or museum, record ID, date; newspaper, date}.
What the records say: {one line per spoken fact, plain words, no internal IDs}.
What we don't know: {one line on the limit of the sources}.
Spotted an error? Reply here — we correct it and note the change.
```

---

## 3. Facebook Reels (`Facebook Page: Objects of Asia > Create Reel`)

### 3.1. Reel Description / Caption (Dòng 1 ≤ 90 ký tự hiển thị trước `...more` [`AX-1`, `D-029`]; Dòng 2 ghi nguồn [`AX-8`] — copy-paste)
```text
{Single punchy line <= 90 chars that fits before ...more}

Image: real photograph (CC0), {Object Title}, {Museum Name}, {Accession Number}. Research & editorial: Objects of Asia (independent project). Narration: AI voice. #{Tag1} #{Tag2} #museum #arthistory
```

### 3.2. Các ô chọn trên Facebook Reels (`CH-5`, `D-031`)
| Mục cài đặt | Giá trị chọn |
| :--- | :--- |
| **Cover / Thumbnail** | Chọn khung hình đầu có chữ tiêu đề mở đầu (`AX-1`) |
| **AI Info / Label (Nhãn thông tin AI của Meta)** | **Bật (On)** — theo quyết định `D-031` và quy định của Meta (`SRC-123`) |
| **Audience / Visibility** | **Public** |

### 3.3. Pinned Comment trên Facebook Reels (Tách 2 đoạn: Đoạn 1 cho `AX-9` + Đoạn 2 cho `AX-8`, copy-paste)
```text
{Short viewer question ending with ?}

Sources: {archive or museum, record ID, date; newspaper, date}.
What the records say: {one line per spoken fact, plain words, no internal IDs}.
What we don't know: {one line on the limit of the sources}.
Spotted an error? Reply here — we correct it and note the change.
```

---

## 3b. Bài đăng ảnh đi kèm (AMN-8, `D-133`)
Ảnh ở `{thư mục bộ ảnh}` (01 là cả hiện vật chỉ ghi tên tác phẩm, 02 là thẻ hồ sơ, còn lại là khung cắt, tối đa 35), đăng đúng thứ tự. Caption: dòng 1 ≤ 90 ký tự (`AX-1`), dòng 2 ghi nguồn (`AX-8`); nhãn AI tắt khi chỉ dùng ảnh bảo tàng thật.
```text
{caption bài ảnh}
```

## 4. Sau khi đăng xong
1. Chụp màn hình hoặc dán link bài đăng và báo **số phút thực tế owner đã dùng để đăng** cho trợ lý ghi vào `{link to Results.md}` (`KPI-7`, `D-032`).
