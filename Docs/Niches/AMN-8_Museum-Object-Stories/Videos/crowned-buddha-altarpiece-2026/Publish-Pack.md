# Bản Copy-Paste Đăng Video (Publish Pack) — Video 06, bản tiếng Anh: Khám thờ Đức Phật đội vương miện (`1942.149`)

| Trường | Giá trị |
| :--- | :--- |
| Video | `AMN-8`, video 06, bản tiếng Anh — [S2_facts-and-script.md](S2_facts-and-script.md) |
| Kịch bản gốc | [S2_facts-and-script.md](S2_facts-and-script.md) (bản 0.5.0, owner đã duyệt thoại 2026-11-13) |
| Quy chuẩn áp dụng | [Platform-Settings.md](../../Channel/Platform-Settings.md) (`CH-5`), [Editorial-and-Trust.md](../../Channel/Editorial-and-Trust.md) (`CH-9`, `CH-10`) |
| Nền tảng | **YouTube Shorts và Facebook Reels** (`D-046`, `D-048`); bản tiếng Việt đăng riêng TikTok ở [vi/Publish-Pack_vi.md](vi/Publish-Pack_vi.md) |
| Trạng thái đăng | Chưa đăng — bản dựng `VP-003` (giọng AI tiếng Anh do owner tạo, 2026-11-13) đã đủ kiểm bằng máy, chờ owner xem trên điện thoại |
| Bước tiếp theo | Owner xem bản dựng, tải lên Private, kiểm, chuyển Public rồi báo link và số phút để ghi vào [Results.md](Results.md) |

## At a glance — File cần lấy để tải lên & Truy vết Góc nhìn Người xem (`AX` & `SRC`)
| Hạng mục | Giá trị / Đường dẫn file | Căn cứ & Góc nhìn người xem (`AX-n`, `SRC-n`) |
| :--- | :--- | :--- |
| **File video cuối (`.mp4`)** | Bản dựng cục bộ `produce/VP-003_en/build/crowned-buddha-altarpiece-2026.mp4` (không nằm trong Git, `D-056`; gửi qua chat); mã hash ở `produce/VP-003_en/build-manifest.json` | 1080×1920, H.264, BT.709, ≈ −14 LUFS, không C2PA (`grep -c -a c2pa` = 0, `D-033`) |
| **File phụ đề (`.srt`)** | `clips/VA-07_subtitles.srt` | Giúp người xem tắt tiếng hoặc nghe tên riêng không quen vẫn hiểu 100% (`AX-10`, `SRC-206`) |
| **Ảnh bìa 9:16 (`.jpg`)** | Khung mở đầu của SC-1: cận pho tượng với câu hỏi mở | Tạo khoảng trống tò mò ở giây 0–2 (`AX-1`, `SRC-204`), chữ không đè vùng mặt thiêng (`CS-007`) |
| **Quy tắc chống quên `AX` trên điện thoại** | Kiểm cơ học bởi `check_docs.py` | 1. **Title (`AX-1`, `AX-7`, `SRC-204`):** Hiển thị trọn ý cốt lõi trước mốc bị cắt (~50–60 ký tự trên điện thoại).<br>2. **Caption Reels (`AX-1`, `AX-8`, `D-029`):** Dòng 1 bắt buộc **≤ 90 ký tự**; phần nguồn và `"Narration: AI voice"` tách xuống dưới sau 1 dòng trống.<br>3. **Pinned Comment (`AX-9`, `AX-8`, `D-033`):** Tách **2 đoạn** (Đoạn 1 là câu hỏi kết thúc bằng dấu `?`; cách 1 dòng trống mới đến Đoạn 2 ghi nguồn và lời mời sửa lỗi).<br>4. **Tags YouTube (`SRC-204`):** Chỉ điền các từ dễ gõ sai chính tả hoặc tên riêng không dấu. |

---

## 0. Bảng đối chiếu nội bộ cho bình luận nguồn (`D-053`, `AX-8`, `CH-9` — KHÔNG copy mã `F-n` / `SRC-n` để đăng)
*Lưu ý: Đoạn 2 của mỗi bình luận ghim (`§1.5`, `§2.3`) là phần copy-paste gửi người xem — luôn viết **tên đầy đủ của kho lưu trữ, tác giả, năm và mã hiện vật**, tuyệt đối **không** đưa mã nội bộ `F-n` / `SRC-n`; đường dẫn (`URL`) đặt ở phần mô tả (`§1.2`). Bảng này dùng để truy vết cho `prepublish.py` (`PP-12`, `PP-13`).*
| Dòng trong bình luận | F-n của kịch bản | Tên nguồn đầy đủ & mã nội bộ (`SRC-n`) |
| :--- | :--- | :--- |
| Cleveland records the altarpiece as bronze, 26.8 cm tall, mid-1100s, Angkor Wat period | F-1 | The Cleveland Museum of Art, *Altarpiece with Buddha Enthroned*, 1942.149 (`SRC-322`, `SRC-323`) |
| The museum describes the canopy above as recalling the Bodhi tree and a small object in the hands as interpreted as a lotus bud | F-2 | CMA 1942.149 (`SRC-322`) |
| The museum says the crown and jewels indicate a transcendent Buddha, not the historical Buddha | F-3 | CMA 1942.149 (`SRC-322`) |
| The comparison piece from Mathura, c. 120 CE, is a stone carving in a simple monastic robe, without a crown | F-4 | CMA 1970.63 (`SRC-324`) |
| Small bronzes like this were used in tantric practice as personal meditation images or in ritual | F-5 | CMA 1942.149 (`SRC-322`) |
| The museum records it as found in Vietnam, near Ho Chi Minh City | F-6 | CMA 1942.149 (`SRC-322`, `SRC-323`) |
| Provenance: the Paris collector Bouasse-Lebel, then the dealer Paul Mallon, who sold it to Cleveland in 1942 | F-7 | CMA 1942.149 (`SRC-322`, `SRC-323`) |
| The artisan who cast it is unknown | F-8 | CMA 1942.149 (`SRC-322`, `SRC-323`) |
| In Khmer Buddhist art a crown and jewels signify spiritual sovereignty, not worldly wealth or power | F-12 | The Met 2019.451 and CMA 1942.149 (`SRC-328`) |
| What we don't know: the artisan who cast it, and the exact identity of the Buddha | giới hạn của nguồn | CMA 1942.149 (`SRC-322`) |

Dữ kiện F-n có nói trong lời đọc mà không vào bình luận: không có.

---

## 1. YouTube Shorts (`YouTube Studio > Create > Upload videos`)

### 1.1. Title (Tiêu đề — căn cứ `SRC-204`, phục vụ `AX-1` & `AX-7`, copy-paste)
```text
Why does this meditating Buddha wear a royal crown?
```

### 1.2. Description (Mô tả — ẩn trong ngăn kéo YouTube nên ghi đầy đủ khối minh bạch `D-033` & nguồn cho người xem muốn kiểm chứng `AX-8`, copy-paste)
```text
A 26.8 cm bronze altarpiece from the 12th century, found near modern Ho Chi Minh City, revealing a side of Angkor rarely discussed.

Image: real museum photographs (CC0 Public Domain) of Altarpiece with Buddha Enthroned, Cambodia/Vietnam, Angkor Wat period, mid-1100s, The Cleveland Museum of Art, 1942.149, https://www.clevelandart.org/art/1942.149; comparison: Stele with the Buddha Shakyamuni, India, Mathura, c. 120 CE, The Cleveland Museum of Art, 1970.63, https://www.clevelandart.org/art/1970.63.
Script: researched and edited independently by Objects of Asia (graphics and map made in-house from Natural Earth data).
Narration: AI voice.
Independent educational project; not affiliated with or endorsed by The Cleveland Museum of Art.

Sources:
1. The Cleveland Museum of Art, Altarpiece with Buddha Enthroned (1942.149), collection record read 2026-11-11.
2. The Cleveland Museum of Art, Stele with the Buddha Shakyamuni (1970.63), record read 2026-11-11.
3. The Metropolitan Museum of Art, collection object 2019.451.

#Angkor #BuddhistArt #MuseumStories #AncientAsia
```

### 1.3. Tags (Thẻ từ khóa trong `Show more > Tags` — căn cứ `SRC-204`: chỉ điền từ dễ gõ sai chính tả & tên riêng không dấu, copy-paste)
```text
Angkor, Angkor Wat, Cleveland Museum, crowned Buddha, Khmer bronze, Bien Hoa, Buddhist art, Sambhogakaya, museum object
```

### 1.4. Các ô chọn nhanh trong YouTube Studio (`CH-5`)
| Ô cài đặt | Giá trị chọn |
| :--- | :--- |
| **Thumbnail** | Khung mở đầu SC-1 cận cảnh pho tượng (`AX-1`) |
| **Playlists** | Danh sách phát `Museum Object Stories` |
| **Audience** | **No, it's not made for kids** (`SRC-162`) |
| **Paid promotion** | **Không tích** (`SRC-207`) |
| **Altered content** | **No** (hình ảnh là ảnh chụp bảo tàng thật CC0 và đồ họa phẳng; giọng AI đã khai báo ở mô tả và thẻ cuối video, `SRC-192`, `D-018`) |
| **Language and captions certification** | Video language: **English** · Caption certification: **This content has never aired on television in the U.S.** |
| **Category** | **Education** |
| **Shorts remixing** | **Allow video and audio remixing** |
| **Comments** | **On** (Moderation: **Basic**) |
| **Video elements > Subtitles** | Bấm **Add** → **Upload file** → **With timing** → chọn `clips/VA-07_subtitles.srt` (`AX-10`, `SRC-206`) |
| **Visibility** | Đặt **Private** trước → mở điện thoại kiểm tra hình/tiếng/phụ đề → đổi sang **Public** (`C7`) |

### 1.5. Pinned Comment trên YouTube (Tách 2 đoạn: Đoạn 1 hỏi người xem `AX-9` + Đoạn 2 ghi nguồn `AX-8`, copy-paste)
```text
A Buddha in a king's crown and jewels: what does that image say to you about awakening?

Sources: The Cleveland Museum of Art, Altarpiece with Buddha Enthroned (1942.149) and Stele with the Buddha Shakyamuni (1970.63), records read 2026-11-11; The Metropolitan Museum of Art, object 2019.451.
What the records say: Cleveland records the bronze altarpiece as 26.8 cm tall, from the mid-1100s, Angkor Wat period. The museum describes the canopy above as recalling the Bodhi tree and a small object in the hands as interpreted as a lotus bud. It says the crown and jewels indicate a transcendent Buddha, not the historical Buddha, and that small bronzes like this were used in tantric practice as personal meditation images or in ritual. The stone Buddha from Mathura (c. 120 CE) wears a simple monastic robe and no crown. The piece is recorded as found in Vietnam, near Ho Chi Minh City, and passed through the Paris collector Bouasse-Lebel and the dealer Paul Mallon before Cleveland bought it in 1942. In Khmer Buddhist art, a crown and jewels signify spiritual sovereignty, not worldly wealth or power.
What we don't know: the artisan who cast it, and the exact identity of the Buddha. We present the museums' readings and have not verified them independently.
Spotted an error? Reply here and we will correct it and note the change.
```

---

## 2. Facebook Reels (`Facebook Page: Objects of Asia > Create Reel`)

### 2.1. Reel Description / Caption (Dòng 1 ≤ 90 ký tự hiển thị trước `...more` [`AX-1`, `D-029`]; Dòng 2 ghi nguồn [`AX-8`] — copy-paste)
```text
Why does this meditating Buddha wear a royal crown?

Image: real museum photographs (CC0), Altarpiece with Buddha Enthroned, The Cleveland Museum of Art, 1942.149. Script & fact-check: Objects of Asia team. Narration: AI voice. #Angkor #BuddhistArt #MuseumStories
```

### 2.2. Các ô chọn trên Facebook Reels (`CH-5`, `D-031`)
| Mục cài đặt | Giá trị chọn |
| :--- | :--- |
| **Cover / Thumbnail** | Chọn khung hình đầu có chữ tiêu đề mở đầu (`AX-1`) |
| **AI Info / Label (Nhãn thông tin AI của Meta)** | **Bật (On)** — theo quyết định `D-031` và quy định của Meta (`SRC-123`) |
| **Audience / Visibility** | **Public** (đặt thử ở chế độ hạn chế trước nếu Facebook cho phép, rồi kiểm trên điện thoại) |

### 2.3. Pinned Comment trên Facebook Reels (Tách 2 đoạn: Đoạn 1 cho `AX-9` + Đoạn 2 cho `AX-8`, copy-paste)
```text
A Buddha in a king's crown and jewels: what does that image say to you about awakening?

Sources: The Cleveland Museum of Art, Altarpiece with Buddha Enthroned (1942.149) and Stele with the Buddha Shakyamuni (1970.63), records read 2026-11-11; The Metropolitan Museum of Art, object 2019.451.
What the records say: Cleveland records the bronze altarpiece as 26.8 cm tall, from the mid-1100s, Angkor Wat period. The museum describes the canopy above as recalling the Bodhi tree and a small object in the hands as interpreted as a lotus bud. It says the crown and jewels indicate a transcendent Buddha, not the historical Buddha, and that small bronzes like this were used in tantric practice as personal meditation images or in ritual. The stone Buddha from Mathura (c. 120 CE) wears a simple monastic robe and no crown. The piece is recorded as found in Vietnam, near Ho Chi Minh City, and passed through the Paris collector Bouasse-Lebel and the dealer Paul Mallon before Cleveland bought it in 1942. In Khmer Buddhist art, a crown and jewels signify spiritual sovereignty, not worldly wealth or power.
What we don't know: the artisan who cast it, and the exact identity of the Buddha. We present the museums' readings and have not verified them independently.
Spotted an error? Reply here and we will correct it and note the change.
```

---

## 3. Sau khi đăng xong
1. Chụp màn hình hoặc dán link bài đăng và báo **số phút thực tế owner đã dùng để đăng** cho trợ lý ghi vào [Results.md](Results.md) (`KPI-7`, `D-032`).
2. Đọc số liệu sau **7 ngày** theo `read-channel-results`; số bản tiếng Anh ghi riêng, không gộp với số TikTok của bản tiếng Việt.
