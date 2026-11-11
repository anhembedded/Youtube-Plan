# Bản Copy-Paste Đăng Video (Publish Pack) — Video 07: Đoản kiếm Đông Sơn (`2000.139`)

| Trường | Giá trị |
| :--- | :--- |
| Video | `AMN-8`, video 07 — [S2_facts-and-script.md](S2_facts-and-script.md) |
| Kịch bản gốc | [S2_facts-and-script.md](S2_facts-and-script.md) (bản 0.7, owner đã duyệt 2026-11-11) |
| Quy chuẩn áp dụng | [Platform-Settings.md](../../Channel/Platform-Settings.md) (`CH-5`), [Editorial-and-Trust.md](../../Channel/Editorial-and-Trust.md) (`CH-9`, `CH-10`) |
| Trạng thái đăng | Chưa đăng (TikTok chỉ có bản tiếng Việt, D-048: xem [vi/Publish-Pack_vi.md](vi/Publish-Pack_vi.md)) — chờ owner tạo giọng, trợ lý dựng bằng `build.py` (D-056, file `.mp4` ở máy, gửi qua chat) và kiểm bản dựng |
| Bước tiếp theo | Owner mở từng mục §1, §2 bên dưới để copy-paste khi đăng; sau khi xong ghi số phút vào [Results.md](Results.md) |

## At a glance — File cần lấy để tải lên & Truy vết Góc nhìn Người xem (`AX` & `SRC`)
| Hạng mục | Giá trị / Đường dẫn file | Căn cứ & Góc nhìn người xem (`AX-n`, `SRC-n`) |
| :--- | :--- | :--- |
| **File video cuối (`.mp4`)** | Bản dựng cục bộ `build/` (không nằm trong Git, D-056); đường dẫn và `sha256` nằm ở `build-manifest.json` sau khi dựng | 1080×1920, H.264, BT.709, ≈ −14 LUFS, không C2PA (`grep -c -a c2pa` = 0, `D-033`) |
| **File phụ đề (`.srt`)** | `clips/VA-10_subtitles.srt` (sinh khi có giọng) | Giúp người xem tắt tiếng hoặc nghe tên riêng không quen vẫn hiểu 100% (`AX-10`, `SRC-206`) |
| **Ảnh bìa 9:16 (`.jpg`)** | Khung mở đầu của SC-1: cận chuôi đồng với hoa văn xoắn ốc và chữ `LOOK AT THE HANDLE` | Tạo khoảng trống tò mò ở giây 0–2 (`AX-1`, `SRC-204`), chữ không đè vùng mặt (`CS-007`) |
| **Quy tắc chống quên `AX` trên điện thoại** | Kiểm cơ học bởi `check_docs.py` | 1. **Title (`AX-1`, `AX-7`, `SRC-204`):** Hiển thị trọn ý cốt lõi trước mốc bị cắt (~50–60 ký tự trên điện thoại).<br>2. **Caption TikTok/Reels (`AX-1`, `AX-8`, `D-029`):** Dòng 1 bắt buộc **≤ 90 ký tự** để người xem đọc trọn vẹn mà không cần bấm `...more` (tránh bung hộp chữ che mất nửa dưới video và phụ đề `y = 1460`); phần nguồn và `"Narration: AI voice"` tách xuống dưới sau 1 dòng trống.<br>3. **Pinned Comment (`AX-9`, `AX-8`, `D-033`):** Bắt buộc tách **2 đoạn riêng biệt** (Đoạn 1 là câu hỏi tương tác kết thúc bằng dấu `?` để người xem trả lời ngay cho `AX-9`; cách 1 dòng trống mới đến Đoạn 2 ghi nguồn và lời mời sửa lỗi cho `AX-8`).<br>4. **Tags YouTube (`SRC-204`):** Chỉ điền các từ dễ gõ sai chính tả hoặc tên riêng không dấu theo đúng hướng dẫn của YouTube (`SRC-204`). |

---

## 0. Bảng đối chiếu nội bộ cho bình luận nguồn (`D-053`, `AX-8`, `CH-9` — KHÔNG copy mã `F-n` / `SRC-n` để đăng)
*Lưu ý: Đoạn 2 của mỗi bình luận ghim (`§1.5`, `§2.3`, `§3.3`) là phần copy-paste gửi người xem — luôn viết **tên đầy đủ của kho lưu trữ, sách, bài viết, tác giả, năm và mã hiện vật** để người xem tự kiểm được, tuyệt đối **không** đưa mã nội bộ `F-n` / `SRC-n`; đường dẫn (`URL`) đặt ở phần mô tả (`§1.2`), không đặt ở bình luận. Bảng này dùng để truy vết cho `prepublish.py` (`PP-12`, `PP-13`); bản tiếng Việt (`Publish-Pack_vi.md`) có bảng riêng.*
| Dòng trong bình luận | F-n của kịch bản | Tên nguồn đầy đủ & mã nội bộ (`SRC-n`) |
| :--- | :--- | :--- |
| What the records say: the Met dates it about the 5th to 2nd century BCE and lists bronze and iron | F-1 | The Metropolitan Museum of Art, *Short Sword*, 2000.139 (`SRC-329`) |
| What the records say: the Met says the hilt carries a pattern of linked spirals found on other Dong Son bronzes and pottery, and calls a hilt of this form and pattern unprecedented up to this point | F-2, F-3 | Met 2000.139 (`SRC-329`) |
| What the records say: the Met says it is said to come from Thanh Hoa province | F-4 | Met 2000.139 (`SRC-329`) |
| What the records say: the Met says swords with a very similar hilt, though not of bronze, were still in use in Vietnam and typical of Thailand into the 19th century | F-7 | Met 2000.139 (`SRC-329`) |
| What the records say: the Met reads this as a continuity of more than two thousand years | F-8 | Met 2000.139 (`SRC-329`) |
| What the records say: the comparison sword is dated 5th to 4th century BCE, Chinese, bronze, 46.7 cm | F-10 | Met 12.37.145 (`SRC-331`) |
| What we don't know: how it was made or used, exactly where it was found, whether later swords descend from it, and when the museum wrote its text | giới hạn của nguồn | Met 2000.139 (`SRC-329`) |

Dữ kiện F-n có nói trong lời đọc mà không vào bình luận: F-5 (bối cảnh Đông Sơn, nguồn bối cảnh `SRC-330`, không dùng riêng); F-1 (cách tính "hơn hai nghìn năm") nằm trong tên niên đại của Met.

---

## 1. YouTube Shorts (`YouTube Studio > Create > Upload videos`)

### 1.1. Title (Tiêu đề — căn cứ `SRC-204`, phục vụ `AX-1` & `AX-7`, copy-paste)
- **Phương án 1 (Nhấn vào `AX-7` — phát hiện/cách nhìn mới, hiển thị tốt trên trang tìm kiếm & trang kênh):**
```text
Look at the handle: a 2,000-year-old sword from Vietnam
```
- **Phương án 2 (Nhấn vào `AX-1` — câu hỏi mở khớp trực tiếp với giây 0–2 trên Shorts Feed):**
```text
The handle of a 2,000-year-old sword from Vietnam
```

### 1.2. Description (Mô tả — ẩn trong ngăn kéo YouTube nên ghi đầy đủ khối minh bạch `D-033` & nguồn cho người xem muốn kiểm chứng `AX-8`, copy-paste)
```text
A bronze handle, an iron blade, and a shape the Met reads as carried on for more than two thousand years.

Image: real photographs (Public Domain) of Short Sword, Vietnamese, ca. 5th–2nd century BCE, The Metropolitan Museum of Art, 2000.139, https://www.metmuseum.org/art/collection/search/25370; comparison: Sword, Chinese, 5th–4th century BCE, The Metropolitan Museum of Art, 12.37.145, https://www.metmuseum.org/art/collection/search/25653
Script: researched and edited independently by Objects of Asia (maps and on-screen text made in-house from the sources below).
Narration: AI voice.
Independent educational project; not affiliated with or endorsed by the museum.

Sources:
1. The Metropolitan Museum of Art, Short Sword (2000.139), museum text as published, read 2026-11-11.
2. The Metropolitan Museum of Art, Sword (12.37.145), record read 2026-11-11.
Map data: Natural Earth.

#DongSon #Vietnam #AncientSword
```

### 1.3. Tags (Thẻ từ khóa trong `Show more > Tags` — căn cứ `SRC-204`: chỉ điền từ dễ gõ sai chính tả & tên riêng không dấu, copy-paste)
```text
Dong Son, Dong Son sword, Dongson, Thanh Hoa, Vietnamese history, ancient sword, bronze age, Metropolitan Museum, museum object
```

### 1.4. Các ô chọn nhanh trong YouTube Studio (`CH-5`)
| Ô cài đặt | Giá trị chọn |
| :--- | :--- |
| **Thumbnail** | Tải file `khung mở đầu SC-1` (hoặc chọn khung hình có câu mở đầu) |
| **Playlists** | Để trống (hoặc chọn danh sách phát vùng địa lý khi đã có từ 2 video) |
| **Audience** | **No, it's not made for kids** (`SRC-162`) |
| **Paid promotion** | **Không tích** (`SRC-207`) |
| **Altered content** | **No** (hình ảnh là ảnh chụp bảo tàng thật và đồ họa phẳng; giọng AI đã khai báo ở mô tả và thẻ cuối video, `SRC-192`, `D-018`) |
| **Language and captions certification** | Video language: **English** · Caption certification: **This content has never aired on television in the U.S.** |
| **Category** | **Education** |
| **Shorts remixing** | **Allow video and audio remixing** |
| **Comments** | **On** (Moderation: **Basic**) |
| **Video elements > Subtitles** | Bấm **Add** → **Upload file** → **With timing** → chọn `clips/VA-10_subtitles.srt` (sinh khi có giọng) (`AX-10`, `SRC-206`) |
| **Visibility** | Đặt **Private** trước → mở điện thoại kiểm tra hình/tiếng/phụ đề → đổi sang **Public** (`C7`) |

### 1.5. Pinned Comment trên YouTube (Tách 2 đoạn: Đoạn 1 hỏi người xem `AX-9` + Đoạn 2 ghi nguồn `AX-8`, copy-paste)
```text
Which of the two would you want in your pack on a long journey, and what would decide it?

Sources: The Metropolitan Museum of Art, Short Sword (2000.139) and Sword (12.37.145), museum texts read 2026-11-11.
What the records say: the Met dates the short sword to about the 5th to 2nd century BCE and lists bronze and iron. It says the hilt carries a pattern of linked spirals found on other Dong Son bronzes and pottery, and that a hilt of this form with these spirals is, up to this point, unprecedented. It says the sword is said to come from Thanh Hoa province, that swords with a very similar hilt, though not of bronze, were still in use in Vietnam and typical of Thailand into the 19th century, and it reads this as a continuity of more than two thousand years. The comparison sword is dated 5th to 4th century BCE, Chinese, bronze, 46.7 cm.
What we don't know: how the sword was made or used, exactly where it was found, whether later swords descend from it, and when the museum wrote its text. We repeat the museum's reading; we have not checked it independently.
Spotted an error? Reply here — we correct it and note the change.
```

---

## 2. Facebook Reels (`Facebook Page: Objects of Asia > Create Reel`)

### 2.1. Reel Description / Caption (Dòng 1 ≤ 90 ký tự hiển thị trước `...more` [`AX-1`, `D-029`]; Dòng 2 ghi nguồn [`AX-8`] — copy-paste)
```text
A 2,000-year-old sword: look at the handle, not the blade

Image: real photographs (Public Domain), Short Sword, The Metropolitan Museum of Art, 2000.139. Research & editorial: Objects of Asia (independent project). Narration: AI voice. #DongSon #Vietnam #museum #arthistory
```

### 2.2. Các ô chọn trên Facebook Reels (`CH-5`, `D-031`)
| Mục cài đặt | Giá trị chọn |
| :--- | :--- |
| **Cover / Thumbnail** | Chọn khung hình đầu có chữ tiêu đề mở đầu (`AX-1`) |
| **AI Info / Label (Nhãn thông tin AI của Meta)** | **Bật (On)** — theo quyết định `D-031` và quy định của Meta (`SRC-123`) |
| **Audience / Visibility** | **Public** |

### 2.3. Pinned Comment trên Facebook Reels (Tách 2 đoạn: Đoạn 1 cho `AX-9` + Đoạn 2 cho `AX-8`, copy-paste)
```text
Which of the two would you want in your pack on a long journey, and what would decide it?

Sources: The Metropolitan Museum of Art, Short Sword (2000.139) and Sword (12.37.145), museum texts read 2026-11-11.
What the records say: the Met dates the short sword to about the 5th to 2nd century BCE and lists bronze and iron. It says the hilt carries a pattern of linked spirals found on other Dong Son bronzes and pottery, and that a hilt of this form with these spirals is, up to this point, unprecedented. It says the sword is said to come from Thanh Hoa province, that swords with a very similar hilt, though not of bronze, were still in use in Vietnam and typical of Thailand into the 19th century, and it reads this as a continuity of more than two thousand years. The comparison sword is dated 5th to 4th century BCE, Chinese, bronze, 46.7 cm.
What we don't know: how the sword was made or used, exactly where it was found, whether later swords descend from it, and when the museum wrote its text. We repeat the museum's reading; we have not checked it independently.
Spotted an error? Reply here — we correct it and note the change.
```

---

## 3. Sau khi đăng xong
1. Chụp màn hình hoặc dán link bài đăng và báo **số phút thực tế owner đã dùng để đăng** cho trợ lý ghi vào `[Results.md](Results.md)` (`KPI-7`, `D-032`).
