# Bản Copy-Paste Đăng Video (Publish Pack) — Video 05: Một cái hầm ở Đức Phổ

| Trường | Giá trị |
| :--- | :--- |
| Video | `AMN-8`, video 05 — [S2_facts-and-script.md](S2_facts-and-script.md) |
| Kịch bản gốc | [S2_facts-and-script.md](S2_facts-and-script.md) (bản 0.14, owner đã duyệt bản 0.12 sau khi đọc to, 2026-11-11) |
| Quy chuẩn áp dụng | [Platform-Settings.md](../../Channel/Platform-Settings.md) (`CH-5`), [Editorial-and-Trust.md](../../Channel/Editorial-and-Trust.md) (`CH-9`, `CH-10`, `CH-12`), [D-038](../../../../Decisions/D-038_post-without-waiting-three-per-week.md), [D-046](../../../../Decisions/D-046_drop-tiktok-from-validation.md), [D-053](../../../../Decisions/D-053_amn8-script-stage-vi-review-facts-comment.md) |
| Trạng thái đăng | Chưa đăng — chờ owner xem bản cuối tiếng Anh trên điện thoại rồi tải lên YouTube Shorts và Facebook Reels (TikTok chỉ cho bản tiếng Việt, D-048) |
| Bước tiếp theo | Owner kiểm trên điện thoại (Private trước → Public sau), mở từng mục §1 và §2 để copy-paste, rồi báo link + giờ đăng (giờ Việt Nam) + số phút thực tế vào [Results.md](Results.md) |

## At a glance — File cần lấy để tải lên & Truy vết Góc nhìn Người xem (`AX` & `SRC`)
| Hạng mục | Giá trị / Đường dẫn file | Căn cứ & Góc nhìn người xem (`AX-n`, `SRC-n`) |
| :--- | :--- | :--- |
| **File video cuối (`.mp4`)** | [`final/amn8-05-duc-pho-tunnel-en-v3.mp4`](final/amn8-05-duc-pho-tunnel-en-v3.mp4) (`sha256: c68f041e9ad4`) | 1080×1920, H.264, BT.709, 30 fps, `74,33 s`, `25,2 MiB`, `−14,8 LUFS`, đỉnh thật `−3,6 dBTP`, không C2PA (`grep -c -a c2pa` = 0, `D-033`) |
| **File phụ đề (`.srt`)** | [`clips/VA-10_subtitles.srt`](clips/VA-10_subtitles.srt) | Giúp người xem tắt tiếng hoặc nghe tên riêng không quen vẫn hiểu 100% (`AX-10`, `SRC-206`) |
| **Ảnh bìa 9:16 (`.jpg`)** | khung hình ở giây 4,3 của video (chữ "WHO DUG THIS?" trên cái hố) | Tạo khoảng trống tò mò ở giây đầu (`AX-1`, `SRC-204`), chữ không đè mặt người (`CS-007`) |
| **Quy tắc chống quên `AX` trên điện thoại** | Kiểm cơ học bởi `check_docs.py` | 1. **Title (`AX-1`, `AX-7`, `SRC-204`):** Hiển thị trọn ý cốt lõi trước mốc bị cắt (~50–60 ký tự trên điện thoại).<br>2. **Caption TikTok/Reels (`AX-1`, `AX-8`, `D-029`):** Dòng 1 bắt buộc **≤ 90 ký tự** để người xem đọc trọn vẹn mà không cần bấm `...more` (tránh bung hộp chữ che mất nửa dưới video và phụ đề `y = 1460`); phần nguồn và `"Narration: AI voice"` tách xuống dưới sau 1 dòng trống.<br>3. **Pinned Comment (`AX-9`, `AX-8`, `D-033`):** Bắt buộc tách **2 đoạn riêng biệt** (Đoạn 1 là câu hỏi tương tác kết thúc bằng dấu `?` để người xem trả lời ngay cho `AX-9`; cách 1 dòng trống mới đến Đoạn 2 ghi nguồn và lời mời sửa lỗi cho `AX-8`).<br>4. **Tags YouTube (`SRC-204`):** Chỉ điền các từ dễ gõ sai chính tả hoặc tên riêng không dấu theo đúng hướng dẫn của YouTube (`SRC-204`). |

---

## 0. Bình luận nguồn — bảng đối chiếu (D-053, `AX-8`, `CH-9`)
| Dòng trong bình luận | F-n của kịch bản | Nguồn (`SRC-n`) |
| :--- | :--- | :--- |
| Where: Duc Pho is today a coastal ward in Quảng Ngãi province, central Vietnam | F-13 | SRC-318, SRC-319 |
| What the records say: caption of a US Army photograph, 24 April 1967, three kilometres west of Duc Pho: a soldier is lowered into a tunnel | F-1 | SRC-313 |
| A second photograph, 26 October 1967, eight kilometres west: the caption says soldiers just came out of a cave; the picture shows no cave | F-2, F-4 | SRC-314 |
| A 2019 Vietnamese newspaper says tunnel works in one commune there were completed in 1945–1950 | F-6 | SRC-311 |
| It says the entrance of that tunnel was about 60–80 cm across in 2019 | F-8 | SRC-311 |
| What we don't know: which tunnel the photograph shows, or who dug it; no source links the two | giới hạn của nguồn | SRC-313, SRC-311 |

Dữ kiện F-n có nói trong lời đọc mà không vào bình luận: F-11: chỉ để nói cái hố không phải địa đạo Củ Chi (nơi khác, SRC-310), không phải khẳng định về hồ sơ.

---

## 1. YouTube Shorts (`YouTube Studio > Create > Upload videos`)

### 1.1. Title (Tiêu đề — căn cứ `SRC-204`, phục vụ `AX-1` & `AX-7`, copy-paste)
- **Phương án 1 (32 ký tự — nhấn vào `AX-1`, câu hỏi mở khớp giây đầu):**
```text
Who Dug This Hole? Duc Pho, 1967
```
- **Phương án 2 (32 ký tự — nhấn vào `AX-7`, cách nhìn mới):**
```text
No Record Says Who Dug This Hole
```

### 1.2. Description (Mô tả — khối minh bạch `D-033` & nguồn cho người xem muốn kiểm chứng `AX-8`, copy-paste)
```text
Two US Army photographs taken near Duc Pho in 1967, a Vietnamese newspaper about a tunnel there, and the one thing none of them says.

Image: real photographs (public domain) from the US National Archives at College Park, Maryland: Signal Corps photographs NAID 530613 (https://catalog.archives.gov/id/530613) and NAID 17331470 (https://catalog.archives.gov/id/17331470).
Script: written and fact-checked by the Objects of Asia team from the sources below. Maps and on-screen text: made by the team.
Narration: AI voice.
Independent educational project; not affiliated with or endorsed by any archive or newspaper.

Sources:
1. US National Archives, Signal Corps photographs 111-C-CC39781 (NAID 530613) and 111-CC-44327 (NAID 17331470), 1967: use unrestricted
2. Sài Gòn Giải Phóng, "Địa đạo giữa rừng thiêng", 6 March 2019 (https://www.sggp.org.vn/dia-dao-giua-rung-thieng-post510758.html)
3. UNESCO World Heritage Centre, Cu Chi Tunnels, tentative list ref. 7038 (context for the opening line only)
Map data: Natural Earth.

#DucPho #Vietnam #History
```

### 1.3. Tags (Thẻ từ khóa trong `Show more > Tags` — căn cứ `SRC-204`: chỉ điền từ dễ gõ sai chính tả & tên riêng không dấu, copy-paste)
```text
Duc Pho, DucPho, Quang Ngai, QuangNgai, Cu Chi tunnels, Vietnam tunnel, National Archives, Signal Corps, Sai Gon Giai Phong
```

### 1.4. Các ô chọn nhanh trong YouTube Studio (`CH-5`)
| Ô cài đặt | Giá trị chọn |
| :--- | :--- |
| **Thumbnail** | Chọn khung hình ở giây 4,3 (có chữ "WHO DUG THIS?") |
| **Playlists** | Để trống (hoặc chọn danh sách phát khi đã có từ 2 video cùng loại) |
| **Audience** | **No, it's not made for kids** (`SRC-162`) |
| **Paid promotion** | **Không tích** (`SRC-207`) |
| **Altered content** | **No** (hình là ảnh lưu trữ thật và đồ họa phẳng; giọng AI đã khai báo rõ bằng `"Narration: AI voice"` trong mô tả và thẻ cuối video, `D-018`, `D-033`) |
| **Language and captions certification** | Video language: **English** · Caption certification: **This content has never aired on television in the U.S.** |
| **Category** | **Education** |
| **Shorts remixing** | **Allow video and audio remixing** |
| **Comments** | **On** (Moderation: **Basic**) |
| **Video elements > Subtitles** | Bấm **Add** → **Upload file** → **With timing** → chọn [`clips/VA-10_subtitles.srt`](clips/VA-10_subtitles.srt) (`AX-10`, `SRC-206`) |
| **Visibility** | Đặt **Private** trước → mở điện thoại kiểm tra hình/tiếng/phụ đề → đổi sang **Public** (`C7`) |

### 1.5. Pinned Comment trên YouTube (Tách 2 đoạn: Đoạn 1 hỏi người xem `AX-9`, nói lại câu hỏi của video bằng chữ khác (`CH-12`) + Đoạn 2 là bình luận nguồn `AX-8` theo bảng §0, copy-paste)
```text
Which place near you has a story that no single record seems to tell?

Sources: US National Archives, Signal Corps photographs NAID 530613 and 17331470 (1967); Sài Gòn Giải Phóng, 6 March 2019, "Địa đạo giữa rừng thiêng".
Where: Duc Pho is today a coastal ward in Quảng Ngãi province, central Vietnam.
What the records say: a caption says a soldier is being lowered into a tunnel, 3 km west of Duc Pho, on 24 April 1967. A second caption (26 October 1967, 8 km west) says soldiers came out of a cave; the picture shows none. The newspaper says tunnel works in one commune there were completed in 1945–1950, and that in 2019 the entrance was about 60–80 cm across.
What we don't know: which tunnel the photograph shows, or who dug it. No source links them.
Spotted an error? Reply here — we correct it and note the change.
```

---

## 2. Facebook Reels (`Facebook Page: Objects of Asia > Create Reel`)

### 2.1. Reel Description / Caption (Dòng 1 ≤ 90 ký tự hiển thị trước `...more` [`AX-1`, `D-029`]; Dòng 2 ghi nguồn [`AX-8`] — copy-paste)
```text
Who dug this hole near Duc Pho in 1967? No record says.

Image: real photographs (public domain), US National Archives, NAID 530613 and 17331470. Newspaper: Sài Gòn Giải Phóng, 6 March 2019. Script & fact-check: Objects of Asia team. Narration: AI voice (synthetic). #DucPho #Vietnam #history #archive
```

### 2.2. Các ô chọn trên Facebook Reels (`CH-5`, `D-031`)
| Mục cài đặt | Giá trị chọn |
| :--- | :--- |
| **Cover / Thumbnail** | Chọn khung hình giây 4,3 (có chữ "WHO DUG THIS?") (`AX-1`) |
| **AI Info / Label (Nhãn thông tin AI của Meta)** | **Bật (On)** — theo quyết định `D-031` và quy định của Meta (`SRC-123`) |
| **Audience / Visibility** | **Public** sau khi xem thử trên điện thoại |

### 2.3. Pinned Comment trên Facebook Reels (Tách 2 đoạn: Đoạn 1 cho `AX-9` + Đoạn 2 là bình luận nguồn cho `AX-8`, copy-paste)
```text
Which place near you has a story that no single record seems to tell?

Sources: US National Archives, Signal Corps photographs NAID 530613 and 17331470 (1967); Sài Gòn Giải Phóng, 6 March 2019, "Địa đạo giữa rừng thiêng".
Where: Duc Pho is today a coastal ward in Quảng Ngãi province, central Vietnam.
What the records say: a caption says a soldier is being lowered into a tunnel, 3 km west of Duc Pho, on 24 April 1967. A second caption (26 October 1967, 8 km west) says soldiers came out of a cave; the picture shows none. The newspaper says tunnel works in one commune there were completed in 1945–1950, and that in 2019 the entrance was about 60–80 cm across.
What we don't know: which tunnel the photograph shows, or who dug it. No source links them.
Spotted an error? Reply here — we correct it and note the change.
```

---

## 3. Sau khi đăng xong
1. Gửi link công khai (không kèm thông tin riêng tư), **ngày & giờ đăng (giờ Việt Nam)**, ảnh chụp kiểm tra ban đầu của nền tảng, và báo **số phút thực tế owner đã dùng để xem & đăng** cho trợ lý ghi vào [Results.md](Results.md) (`KPI-7`, `D-032`).
2. Ngày đọc số liệu đầu tiên: đúng **7 ngày sau giờ đăng** (cùng giờ), theo quy trình đọc số liệu kênh.
