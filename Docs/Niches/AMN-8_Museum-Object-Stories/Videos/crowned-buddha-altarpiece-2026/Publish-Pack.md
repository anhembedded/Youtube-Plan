# Bản Copy-Paste Đăng Video (Publish Pack) — Video 06: Khám thờ Đức Phật đội vương miện (`1942.149`)

| Trường | Giá trị |
| :--- | :--- |
| Video | `AMN-8`, video 06 — [S2_facts-and-script.md](S2_facts-and-script.md) |
| Kịch bản gốc | [S2_facts-and-script.md](S2_facts-and-script.md) (bản 0.4.3, owner đã duyệt 2026-11-11) |
| Quy chuẩn áp dụng | [Platform-Settings.md](../../Channel/Platform-Settings.md) (`CH-5`), [Editorial-and-Trust.md](../../Channel/Editorial-and-Trust.md) (`CH-9`, `CH-10`) |
| Trạng thái đăng | Bản dựng thử nghiệm hoàn tất (bản tiếng Việt: [vi/S2_script_vi.md](vi/S2_script_vi.md)) — đã thẩm định độc lập theo `review-video`, chờ owner kiểm trên điện thoại |
| Bước tiếp theo | Owner mở từng mục §1, §2 bên dưới để copy-paste khi đăng; sau khi xong ghi số phút vào [Results.md](Results.md) |

## At a glance — File cần lấy để tải lên & Truy vết Góc nhìn Người xem (`AX` & `SRC`)
| Hạng mục | Giá trị / Đường dẫn file | Căn cứ & Góc nhìn người xem (`AX-n`, `SRC-n`) |
| :--- | :--- | :--- |
| **File video cuối (`.mp4`)** | Bản dựng cục bộ `vi/build/crowned-buddha-altarpiece-2026_vi.mp4` và `build/crowned-buddha-altarpiece-2026_en.mp4` (không nằm trong Git, `D-056`); mã hash nằm ở `build-manifest_vi.json` và `build-manifest.json` | 1080×1920, H.264, BT.709, ≈ −14 LUFS, không C2PA (`grep -c -a c2pa` = 0, `D-033`) |
| **File phụ đề (`.srt`)** | `vi/clips/VA-07_subtitles_vi.srt` & `clips/VA-07_subtitles.srt` | Giúp người xem tắt tiếng hoặc nghe tên riêng không quen vẫn hiểu 100% (`AX-10`, `SRC-206`) |
| **Ảnh bìa 9:16 (`.jpg`)** | Khung mở đầu của SC-1: cận vương miện & vòng cổ hoàng gia với câu hỏi mở | Tạo khoảng trống tò mò ở giây 0–2 (`AX-1`, `SRC-204`), chữ không đè vùng mặt thiêng (`CS-007`) |
| **Quy tắc chống quên `AX` trên điện thoại** | Kiểm cơ học bởi `check_docs.py` | 1. **Title (`AX-1`, `AX-7`, `SRC-204`):** Hiển thị trọn ý cốt lõi trước mốc bị cắt (~50–60 ký tự trên điện thoại).<br>2. **Caption TikTok/Reels (`AX-1`, `AX-8`, `D-029`):** Dòng 1 bắt buộc **≤ 90 ký tự** để người xem đọc trọn vẹn mà không cần bấm `...more` (tránh bung hộp chữ che mất nửa dưới video và phụ đề `y = 1460`); phần nguồn và `"Narration: AI voice"` tách xuống dưới sau 1 dòng trống.<br>3. **Pinned Comment (`AX-9`, `AX-8`, `D-033`):** Bắt buộc tách **2 đoạn riêng biệt** (Đoạn 1 là câu hỏi tương tác kết thúc bằng dấu `?` để người xem trả lời ngay cho `AX-9`; cách 1 dòng trống mới đến Đoạn 2 ghi nguồn và lời mời sửa lỗi cho `AX-8`).<br>4. **Tags YouTube (`SRC-204`):** Chỉ điền các từ dễ gõ sai chính tả hoặc tên riêng không dấu theo đúng hướng dẫn của YouTube (`SRC-204`). |

---

## 0. Bảng đối chiếu nội bộ cho bình luận nguồn (`D-053`, `AX-8`, `CH-9` — KHÔNG copy mã `F-n` / `SRC-n` để đăng)
*Lưu ý: Đoạn 2 của mỗi bình luận ghim (`§1.5`, `§2.3`) là phần copy-paste gửi người xem — luôn viết **tên đầy đủ của kho lưu trữ, sách, bài viết, tác giả, năm và mã hiện vật** để người xem tự kiểm được, tuyệt đối **không** đưa mã nội bộ `F-n` / `SRC-n`; đường dẫn (`URL`) đặt ở phần mô tả (`§1.2`), không đặt ở bình luận. Bảng này dùng để truy vết cho `prepublish.py` (`PP-12`, `PP-13`).*
| Dòng trong bình luận | F-n của kịch bản | Tên nguồn đầy đủ & mã nội bộ (`SRC-n`) |
| :--- | :--- | :--- |
| Cleveland Museum of Art dates it mid-1100s, Angkor Wat period, bronze | F-1, F-6 | The Cleveland Museum of Art, *Altarpiece with Buddha Enthroned*, 1942.149 (`SRC-323`) |
| Cleveland Museum identifies the figure as a Transcendent Buddha (Sambhogakaya) | F-3 | CMA 1942.149 (`SRC-323`) |
| Comparison: Stele with Buddha Shakyamuni, Mathura, c. 120 CE, simple monastic robe, no crown | F-4 | CMA 1970.63 (`SRC-326`) |
| Crown and royal ornaments signify spiritual sovereignty in Khmer Tantric Buddhist art | F-3 | CMA 1942.149 (`SRC-323`), R. D. 1997 |
| Found near modern Ho Chi Minh City / Bien Hoa, Southern Vietnam | F-8 | CMA 1942.149 (`SRC-323`) |
| Suryavarman II reigned when Angkor Wat was built for Vishnu; state turn to Buddhism under Jayavarman VII | F-6, F-7 | Coedès 1968, Higham 2001 |
| What we don't know: the exact artisan who cast it, and the exact monastic lineage that commissioned it | giới hạn của nguồn | CMA 1942.149 (`SRC-323`) |

---

## 1. YouTube Shorts (`YouTube Studio > Create > Upload videos`)

### 1.1. Title (Tiêu đề — căn cứ `SRC-204`, phục vụ `AX-1` & `AX-7`, copy-paste)
- **Phương án 1 (Tiếng Việt — Nhấn vào `AX-7`, phát hiện mới, hiển thị tốt trên Shorts feed):**
```text
Vì sao tượng Phật này lại đội vương miện hoàng gia?
```
- **Phương án 2 (Tiếng Anh — Nhấn vào `AX-1`, câu hỏi mở trực diện):**
```text
Why does this meditating Buddha wear a royal crown?
```

### 1.2. Description (Mô tả — ẩn trong ngăn kéo YouTube nên ghi đầy đủ khối minh bạch `D-033` & nguồn cho người xem muốn kiểm chứng `AX-8`, copy-paste)
```text
A 26.8 cm bronze altarpiece from the 12th century, found near modern Ho Chi Minh City, revealing a side of Angkor rarely discussed.

Image: real museum photographs (CC0 Public Domain) of Altarpiece with Buddha Enthroned, Cambodia/Vietnam, Angkor Wat period, mid-1100s, The Cleveland Museum of Art, 1942.149, https://www.clevelandart.org/art/1942.149; comparison: Stele with the Buddha Shakyamuni, India, Mathura, c. 120 CE, The Cleveland Museum of Art, 1970.63, https://www.clevelandart.org/art/1970.63; Angkor Wat panorama: CC0 Public Domain.
Script: researched and edited independently by Objects of Asia (graphics and map made in-house from Natural Earth data).
Narration: AI voice.
Independent educational project; not affiliated with or endorsed by The Cleveland Museum of Art.

Sources:
1. The Cleveland Museum of Art, Altarpiece with Buddha Enthroned (1942.149), collection record read 2026-11-11.
2. The Cleveland Museum of Art, Stele with the Buddha Shakyamuni (1970.63), record read 2026-11-11.
3. Coedès, G., The Indianized States of Southeast Asia (1968).

#Angkor #BuddhistArt #MuseumStories #AncientAsia
```

### 1.3. Tags (Thẻ từ khóa trong `Show more > Tags` — căn cứ `SRC-204`: chỉ điền từ dễ gõ sai chính tả & tên riêng không dấu, copy-paste)
```text
Angkor, Angkor Wat, Cleveland Museum, crowned Buddha, Khmer bronze, Bien Hoa, Buddhist art, Suryavarman, Jayavarman, museum object
```

### 1.4. Các ô chọn nhanh trong YouTube Studio (`CH-5`)
| Ô cài đặt | Giá trị chọn |
| :--- | :--- |
| **Thumbnail** | Khung mở đầu SC-1 cận cảnh vương miện vàng đồng (`AX-1`) |
| **Playlists** | Danh sách phát `Museum Object Stories` |
| **Audience** | **No, it's not made for kids** (`SRC-162`) |
| **Paid promotion** | **Không tích** (`SRC-207`) |
| **Altered content** | **No** (hình ảnh là ảnh chụp bảo tàng thật CC0 và đồ họa phẳng; giọng AI đã khai báo ở mô tả và thẻ cuối video, `SRC-192`, `D-018`) |
| **Language and captions certification** | Video language: **Vietnamese** (hoặc **English**) · Caption certification: **This content has never aired on television in the U.S.** |
| **Category** | **Education** |
| **Shorts remixing** | **Allow video and audio remixing** |
| **Comments** | **On** (Moderation: **Basic**) |
| **Video elements > Subtitles** | Bấm **Add** → **Upload file** → **With timing** → chọn `vi/clips/VA-07_subtitles_vi.srt` (hoặc `clips/VA-07_subtitles.srt`) (`AX-10`, `SRC-206`) |
| **Visibility** | Đặt **Private** trước → mở điện thoại kiểm tra hình/tiếng/phụ đề → đổi sang **Public** (`C7`) |

### 1.5. Pinned Comment trên YouTube (Tách 2 đoạn: Đoạn 1 hỏi người xem `AX-9` + Đoạn 2 ghi nguồn `AX-8`, copy-paste)
```text
Bạn đã từng nghe về Đức Phật ở cõi Báo thân (Sambhogakaya) chưa, hay bạn chỉ quen với hình tượng Phật Thích Ca lịch sử?

Sources: The Cleveland Museum of Art, Altarpiece with Buddha Enthroned (1942.149) and Stele with Buddha Shakyamuni (1970.63), records read 2026-11-11.
What the records say: CMA dates the bronze altarpiece to the mid-1100s, Angkor Wat period. The museum identifies the figure as a Transcendent Buddha rather than the historical Buddha, with the crown signifying spiritual sovereignty in Khmer Tantric Buddhist art. Found near modern Ho Chi Minh City (Bien Hoa).
What we don't know: the artisan who cast it, and why it was preserved so far from the royal capital. We present the museum's reading for educational purposes.
Spotted an error? Reply here — we correct it and note the change.
```

---

## 2. Facebook Reels (`Facebook Page: Objects of Asia > Create Reel`)

### 2.1. Reel Description / Caption (Dòng 1 ≤ 90 ký tự hiển thị trước `...more` [`AX-1`, `D-029`]; Dòng 2 ghi nguồn [`AX-8`] — copy-paste)
```text
Vì sao một bức tượng Phật đang ngồi thiền lại đội chiếc vương miện hoàng gia?

Ảnh: bảo tàng thật CC0, Khám thờ Đức Phật đội vương miện, The Cleveland Museum of Art, 1942.149. Nghiên cứu & biên tập: Objects of Asia (dự án giáo dục độc lập). Giọng đọc: AI voice. #Angkor #PhatGiao #BaoTang #LichSu
```

### 2.2. Các ô chọn trên Facebook Reels (`CH-5`, `D-031`)
| Mục cài đặt | Giá trị chọn |
| :--- | :--- |
| **Cover / Thumbnail** | Chọn khung hình đầu có chữ tiêu đề mở đầu (`AX-1`) |
| **AI Info / Label (Nhãn thông tin AI của Meta)** | **Bật (On)** — theo quyết định `D-031` và quy định của Meta (`SRC-123`) |
| **Audience / Visibility** | **Public** |

### 2.3. Pinned Comment trên Facebook Reels (Tách 2 đoạn: Đoạn 1 cho `AX-9` + Đoạn 2 cho `AX-8`, copy-paste)
```text
Bạn đã từng nghe về Đức Phật ở cõi Báo thân (Sambhogakaya) chưa, hay bạn chỉ quen với hình tượng Phật Thích Ca lịch sử?

Sources: The Cleveland Museum of Art, Altarpiece with Buddha Enthroned (1942.149) and Stele with Buddha Shakyamuni (1970.63), records read 2026-11-11.
What the records say: CMA dates the bronze altarpiece to the mid-1100s, Angkor Wat period. The museum identifies the figure as a Transcendent Buddha rather than the historical Buddha, with the crown signifying spiritual sovereignty in Khmer Tantric Buddhist art. Found near modern Ho Chi Minh City (Bien Hoa).
What we don't know: the artisan who cast it, and why it was preserved so far from the royal capital. We present the museum's reading for educational purposes.
Spotted an error? Reply here — we correct it and note the change.
```

---

## 3. Sau khi đăng xong
1. Chụp màn hình hoặc dán link bài đăng và báo **số phút thực tế owner đã dùng để đăng** cho trợ lý ghi vào `[Results.md](Results.md)` (`KPI-7`, `D-032`).

