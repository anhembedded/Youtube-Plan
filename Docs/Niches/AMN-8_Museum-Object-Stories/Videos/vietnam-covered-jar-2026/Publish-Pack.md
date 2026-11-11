# Bản Copy-Paste Đăng Video (Publish Pack) — Video 03: Hũ gốm Việt Nam chợ trời Bangkok

| Trường | Giá trị |
| :--- | :--- |
| Video | `AMN-8`, video 03 — [S3_facts-and-script.md](S3_facts-and-script.md) |
| Kịch bản gốc | [S3_facts-and-script.md](S3_facts-and-script.md) (bản 0.2, owner đã duyệt 2026-11-10 + Phương án 1 AI disclosure) |
| Quy chuẩn áp dụng | [Platform-Settings.md](../../Channel/Platform-Settings.md) (`CH-5`), [Editorial-and-Trust.md](../../Channel/Editorial-and-Trust.md) (`CH-9`, `CH-10`), [D-038](../../../../Decisions/D-038_post-without-waiting-three-per-week.md), [D-046](../../../../Decisions/D-046_drop-tiktok-from-validation.md) |
| Trạng thái đăng | Chưa đăng — chờ owner xem duyệt bản `v2` (`2795ff83d7eb`) trên điện thoại rồi tải lên YouTube Shorts và Facebook Reels (TikTok đã bỏ theo D-046) |
| Bước tiếp theo | Owner kiểm trên điện thoại (Private trước → Public sau), mở từng mục §1 và §2 bên dưới để copy-paste khi đăng (~3 video/tuần, cùng khung giờ với video 01–02 theo D-038), rồi báo link + giờ đăng (giờ Việt Nam) + số phút thực tế vào [Results.md](Results.md) |

## At a glance — File cần lấy để tải lên & Truy vết Góc nhìn Người xem (`AX` & `SRC`)
| Hạng mục | Giá trị / Đường dẫn file | Căn cứ & Góc nhìn người xem (`AX-n`, `SRC-n`) |
| :--- | :--- | :--- |
| **File video cuối (`.mp4`)** | [`final/amn8-03-vietnam-covered-jar-v2.mp4`](final/amn8-03-vietnam-covered-jar-v2.mp4) (`sha256: 2795ff83d7eb`) | 1080×1920, H.264 High, BT.709, 30 fps, `103,70 s`, `31,0 MiB`, `−14,6 LUFS`, đỉnh `−4,0 dBFS`, `33` SFX, không C2PA (`0`, `D-033`; bản `v1` giữ nguyên tại `final/`) |
| **File phụ đề (`.srt`)** | [`clips/VA-09_subtitles.srt`](clips/VA-09_subtitles.srt) | `41` cues (`≤ 42` ký tự/dòng, `≥ 0,8 s`, `≤ 20 cps`), giúp người xem tắt tiếng hoặc nghe tên riêng Việt Nam (*Hội An*) vẫn hiểu trọn vẹn (`AX-10`, `SRC-206`) |
| **Ảnh bìa 9:16 (`.jpg`)** | [`images/VA-25_thumbnail-bangkok-find.jpg`](images/VA-25_thumbnail-bangkok-find.jpg) | Tiêu đề `"A BANGKOK FLEA-MARKET FIND"` đặt gọn trên nền tối phía trên thân hũ, không cắt nắp gỗ (`AX-1`, `SRC-204`) |
| **Quy tắc chống quên `AX` trên điện thoại** | Kiểm cơ học bởi `check_docs.py` & `prepublish.py` | 1. **Title (`AX-1`, `AX-7`, `SRC-204`):** Hiển thị trọn ý cốt lõi trong ~50–55 ký tự đầu trên màn hình điện thoại.<br>2. **Caption Reels (`AX-1`, `AX-8`, `D-029`):** Dòng 1 dài **≤ 90 ký tự** để không cần bấm `...more` (tránh bung hộp chữ che mất phụ đề `y = 1460`); phần nguồn và `"Narration: AI voice"` tách xuống dưới sau 1 dòng trống.<br>3. **Pinned Comment (`AX-9`, `AX-8`, `D-033`):** Tách **2 đoạn riêng biệt** (Đoạn 1 là câu hỏi kết thúc bằng dấu `?` cho `AX-9`; cách 1 dòng trống đến Đoạn 2 ghi nguồn và lời mời sửa lỗi cho `AX-8`).<br>4. **Tags YouTube (`SRC-204`):** Chỉ điền các từ dễ gõ sai chính tả hoặc tên riêng không dấu theo hướng dẫn của YouTube. |

---

## 1. YouTube Shorts (`YouTube Studio > Create > Upload videos`)

### 1.1. Title (Tiêu đề — căn cứ `SRC-204`, phục vụ `AX-1` & `AX-7`, copy-paste)
- **Phương án 1 (50 ký tự — nhấn vào `AX-7`, vừa vặn trong 52 ký tự đầu trên màn hình dọc):**
```text
It Looked Chinese. A Flea-Market Jar Was Vietnamese
```
- **Phương án 2 (47 ký tự — nhấn vào `AX-1`, câu hỏi mở khớp trực tiếp giây 0–2 trên Shorts Feed):**
```text
Wait—Is This "Chinese" Jar Actually Vietnamese?
```

### 1.2. Description (Mô tả — ẩn trong ngăn kéo YouTube nên ghi đầy đủ khối minh bạch `D-033` & nguồn cho người xem muốn kiểm chứng `AX-8`, copy-paste)
```text
Acquired at a Bangkok flea market by 1950, a blue-and-white jar that looks Chinese turns out to be 16th- or 17th-century Vietnamese export stoneware—revealed by its unglazed neck, iron-brown foot wash, and lively brushwork.

Image: real photographs (CC0) of Covered Jar, Vietnam, 1500s–1600s, stoneware with blue and white decoration, The Cleveland Museum of Art, 1998.285 (https://clevelandart.org/art/1998.285); Ming comparison jar, China, 1522–66, CMA 1917.13 (CC0); Chu Dau vase, National Museum of Vietnamese History (CC0); Cu Lao Cham shipwreck ceramic dish (CC0); archival Bangkok street scene, 1948 (Public Domain).
Script: researched and edited independently by Objects of Asia (maps and on-screen text made in-house from the sources below).
Narration: AI voice.
Independent educational project; not affiliated with or endorsed by the museum.

Sources:
1. The Cleveland Museum of Art — Covered Jar (1998.285, 1998.285.a, 1998.285.b) & Ming Jar (1917.13)
2. Victoria and Albert Museum — Jar & Cover (FE.10:1, 2-1987) & Ming sea-ban context
3. Minneapolis Institute of Art — Vietnamese blue-and-white brushwork (2007.19.1)
4. National Museum of Vietnamese History / Wikimedia Commons CC0 & Public Domain archival assets
5. Historical distribution summaries (Central Thailand, Java, Japan, Hoi An wreck)
Map data: Natural Earth.

#Vietnam #Ceramics #MuseumObjects
```

### 1.3. Tags (Thẻ từ khóa trong `Show more > Tags` — căn cứ `SRC-204`: chỉ điền từ dễ gõ sai chính tả & tên riêng không dấu, copy-paste)
```text
Viet Nam, vietnamese ceramics, vietnam pottery, Hoi An, HoiAn, Chu Dau, ChuDau, Gordon Mott, Gordon K Mott, Cleveland Museum, Bangkok flea market, Ming haijin, blue and white stoneware
```

### 1.4. Các ô chọn nhanh trong YouTube Studio (`CH-5`)
| Ô cài đặt | Giá trị chọn |
| :--- | :--- |
| **Thumbnail** | Tải file [`images/VA-25_thumbnail-bangkok-find.jpg`](images/VA-25_thumbnail-bangkok-find.jpg) |
| **Playlists** | Chọn danh sách phát kênh (hoặc để trống nếu chưa tạo nhóm) |
| **Audience** | **No, it's not made for kids** (`SRC-162`) |
| **Paid promotion** | **Không tích** (`SRC-207`) |
| **Altered content** | **No** (theo Phương án 1 đã được owner duyệt: hình ảnh là ảnh chụp bảo tàng thật và đồ họa phẳng; giọng AI đã khai báo rõ bằng `"Narration: AI voice"` trong mô tả và thẻ cuối video, `D-018`, `D-033`) |
| **Language and captions certification** | Video language: **English** · Caption certification: **This content has never aired on television in the U.S.** |
| **Category** | **Education** |
| **Shorts remixing** | **Allow video and audio remixing** |
| **Comments** | **On** (Moderation: **Basic**) |
| **Video elements > Subtitles** | Bấm **Add** → **Upload file** → **With timing** → chọn [`clips/VA-09_subtitles.srt`](clips/VA-09_subtitles.srt) (`AX-10`, `SRC-206`) |
| **Visibility** | Đặt **Private** trước → mở điện thoại kiểm tra hình/tiếng/phụ đề/vùng chữ UI → đổi sang **Public** (`C7`) |

### 1.5. Pinned Comment trên YouTube (Tách 2 đoạn: Đoạn 1 hỏi người xem `AX-9` + Đoạn 2 ghi nguồn `AX-8`, copy-paste)
```text
What gave this jar away first for you—the unglazed neck, the brown-washed foot, or the loose brushwork?

Sources: Cleveland Museum of Art (1998.285), V&A London (FE.10:1, 2-1987), Minneapolis Institute of Art (2007.19.1), Natural Earth. Spotted an error? Reply here — we correct it and note the change.
```

---

## 2. Facebook Reels (`Facebook Page: Objects of Asia > Create Reel`)

### 2.1. Reel Description / Caption (Dòng 1 dài 62 ký tự ≤ 90 ký tự hiển thị trước `...more` [`AX-1`, `D-029`]; Dòng 2 ghi nguồn [`AX-8`] — copy-paste)
```text
Acquired in Bangkok by 1950—and it wasn't Chinese after all.

Image: real photograph (CC0), Covered Jar, The Cleveland Museum of Art, 1998.285. Research & editorial: Objects of Asia (independent project). Narration: AI voice. #vietnam #ceramics #museum #arthistory
```

### 2.2. Các ô chọn trên Facebook Reels (`CH-5`, `D-031`)
| Ô cài đặt | Giá trị chọn |
| :--- | :--- |
| **Cover / Thumbnail** | Chọn khung hình đầu có chữ `"A BANGKOK FLEA-MARKET FIND"` hoặc tải [`images/VA-25_thumbnail-bangkok-find.jpg`](images/VA-25_thumbnail-bangkok-find.jpg) (`AX-1`) |
| **AI Info / Label (Nhãn thông tin AI của Meta)** | **Bật (On)** — theo quyết định `D-031`, Phương án 1 đã duyệt và quy định của Meta (`SRC-123`) |
| **Audience / Visibility** | Thử/xem nháp riêng hoặc kiểm ngay trên điện thoại trước khi đặt **Public** |

### 2.3. Pinned Comment trên Facebook Reels (Tách 2 đoạn: Đoạn 1 cho `AX-9` + Đoạn 2 cho `AX-8`, copy-paste)
```text
What gave this jar away first for you—the unglazed neck, the brown-washed foot, or the loose brushwork?

Sources: Cleveland Museum of Art (1998.285), V&A London (FE.10:1, 2-1987), Minneapolis Institute of Art (2007.19.1), Natural Earth. Spotted an error? Reply here — we correct it and note the change.
```

---

## 3. Sau khi đăng xong
1. Gửi link công khai (không kèm thông tin riêng tư), **ngày & giờ đăng (giờ Việt Nam)**, ảnh chụp kiểm tra ban đầu của nền tảng (bản quyền/hạn chế), và báo **số phút thực tế owner đã dùng để xem & đăng** cho trợ lý ghi vào [Results.md](Results.md) (`KPI-7`, `D-032`).
2. Ngày đọc số liệu đầu tiên: đúng **7 ngày sau giờ đăng** (cùng giờ), theo quy trình đọc số liệu kênh.
