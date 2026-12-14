# Gói Xuất bản Video (Publishing Package — Short 9:16)

| Trường | Giá trị |
| :--- | :--- |
| **Video** | `AMN-13`, `EP-03` Short — *Before the Huey: Vietnam's Flying Banana* ([`05_SCRIPT.md`](../05_SCRIPT.md) `v1.2`) |
| **Kịch bản & Nguồn gốc** | [`05_SCRIPT.md`](../05_SCRIPT.md) (`v1.2`) · [`02_SOURCE_DOSSIER.md`](../../../02_SOURCE_DOSSIER.md) · [`08_FINAL_QC.md`](../08_FINAL_QC.md) (`🟢 PASS HG-3`) |
| **Quy chuẩn áp dụng** | [`Platform-Settings.md`](../../../../../Channel/Platform-Settings.md) (`CH-5`), [`Editorial-and-Trust.md`](../../../../../Channel/Editorial-and-Trust.md) (`CH-9`, `CH-10`), `D-012 / D-038 / D-046 / D-088` |
| Trạng thái đăng | Chưa đăng — Đã duyệt HG-3 (SRC-611, sha256_12: 7348dee9e471), sẵn sàng đăng YouTube Shorts & Facebook Reels (2026-12-14) |
| **Bước tiếp theo** | Owner mở mục §1 (YouTube Shorts) và §2 (Facebook Reels) để tải file ở chế độ **Private**, kiểm tra quét bản quyền (`Content ID`), xem lại trên điện thoại rồi chuyển **Public**; sau khi xong ghi link công khai và số phút (`KPI-7`) vào [`Results.md`](../../../Results.md). |

## At a glance — Tệp tải lên & Kiểm chứng kỹ thuật (`VP-044_short_en`)

| Hạng mục | Tệp khóa (`7348dee9e471`) | Thông số đo thực tế (`08_FINAL_QC.md`) |
| :--- | :--- | :--- |
| **Video chuẩn (`.mkv`, ưu tiên tải YouTube)** | [`before-the-huey-vietnams-flying-banana-short.mkv`](../../../produce/VP-044_short_en/build/before-the-huey-vietnams-flying-banana-short.mkv) | `1080×1920` (`9:16`), `30 fps`, `52.70 s`, `5.41 MiB`, `sha256_12: 7348dee9e471`, `c2pa = 0`, `-14.6 LUFS / -1.6 dBTP` |
| **Phụ đề rời YouTube (`.srt`)** | [`before-the-huey-vietnams-flying-banana-short_CC_youtube.srt`](../../../produce/VP-044_short_en/build/before-the-huey-vietnams-flying-banana-short_CC_youtube.srt) | `24` cues `TX-1..4 PASS`, soft track `subrip eng default=0 forced=0` (`D-185`) |
| **Ảnh bìa dọc `9:16` (`.jpg`)** | [`photo-set/cover_9x16.jpg`](photo-set/cover_9x16.jpg) | Trích tại `t = 8.00 s` — rõ nguyên dáng cong `H-21C` + 2 rotor & chữ `"Flying Banana"` trong vùng an toàn |
| **Nền tảng mục tiêu (`D-046`)** | **1.** YouTube Shorts · **2.** Facebook Reels | TikTok đã loại khỏi kiểm chứng EN theo `D-046`; không tải lại video có logo/watermark nền tảng |
| **Biến đổi cần ghi nhận (`PM-9`)** | Phiên bản Short đầu của `EP-03` | `Profile A Short`, `52.70 s` Natural Runtime, giọng `Chuck Miller` (`Audition C [chuckles]` ở `T01`), bản đồ Mercator `1:1`, phụ đề di động `~55 px` (`subtitles_portrait` `98`) |

---

## 0. Bảng đối chiếu nội bộ cho bình luận nguồn & Benchmark thị trường (`D-053`, `PM-12`, `PM-15` — KHÔNG copy-paste khối này để đăng)

*Lưu ý (`D-053` / `PM-12`): Đoạn 2 của mỗi bình luận ghim bên dưới (`§1.5`, `§2.3`) ghi tên đầy đủ của sử liệu/lưu trữ công khai, tuyệt đối **không** chứa mã `F-n`, `SRC-n`, `VA-n` hay URL; đường dẫn Archive.org (đã kiểm `HTTP 200`) chỉ đặt trong phần Mô tả YouTube (`§1.2`).*

| Dòng trong bình luận ghim | `F-n` / `I-n` kịch bản | Tên nguồn đầy đủ & mã nội bộ (`SRC-n`) |
| :--- | :---: | :--- |
| Two U.S. Army H-21C Shawnee companies landed at Saigon in Dec 1961; the Army withdrew the H-21 from Vietnam combat by June 1964 | `F-01` | Lt. Gen. John J. Tolson, *Vietnam Studies: Airmobility, 1961–1971* (`CMH Pub 90-4`, ch. I pp. 13–14, App. p. 270 — `SRC-563`) |
| Early piston engines struggled in Vietnam's tropical heat compared to the Huey's lighter gas turbine | `F-02`, `F-03` | LtCol. William R. Fails, *Marines and Helicopters, 1962–1973* (ch. 2, pp. 28–34 — `SRC-592`) & P. Dorland / J. Nanney, *Dust Off* (`CMH Pub 90-28-1`, p. 68 — `SRC-604`) |
| Hot-humid air and maintenance constraints shaped fleet evolution beyond any single airframe shape | `I-01` | Tổng hợp đối chiếu từ `SRC-592`, `SRC-603`, `SRC-604` |

Dữ kiện F-n có nói trong lời đọc mà không vào bình luận: không có.

### Benchmark YouTube trực tiếp (`PM-15`, đo `youtube_search.py` ngày `2026-12-14`)

| Truy vấn / Video tiêu biểu đang hiển thị | Kênh | Thời lượng | Lượt xem | Nhận xét khác biệt (`Minimum Necessary Differentiation`) |
| :--- | :--- | :---: | ---: | :--- |
| *Piasecki H-21* (`0BG3GI1_a80`) | `Dark Skies` | `9:36` | `300,515` | Bản dài chuyên máy bay; tiêu đề ngắn 2 cụm từ không có mỏ neo tương phản Huey |
| *The H-21 \| America's Banana in Vietnam* (`-eYFtYE1v-U`) | `Johnny Johnson` | `5:47` | `54,907` | Essay tầm trung `5:47`; chưa làm `9:16` Shorts |
| *The Vietnam War: Helicopters* (`kwRhYTYppTQ`) | `PA Veterans Museum` | `3:28` | `106,765` | Clip bảo tàng ngang `16:9` tổng hợp |
| *Piasecki H-21 Shawnee - A Short History...* (`QemQLfgiTlw`) | `A Short History` | `2:43` | `9,946` | Định dạng `16:9` cũ, thiếu kể chuyện đối chiếu piston/turbine |
| *H-21 Flying Banana* (`tKPeAb_7w3g`) | `ian brashear` | `0:55` | `355` | Đoạn phim ngắn thô không lời bình sử liệu hay phụ đề |

- **Kết luận định vị (`Search + Shorts Feed`):** Chưa có kênh tài liệu `9:16` làm tốt cú móc *Before the Huey* đối chiếu trực tiếp giữa chiếc H-21 *"Flying Banana"* với hình ảnh Huey quen thuộc. Tiêu đề **`Before the Huey: Vietnam's Flying Banana`** (`40` ký tự) ngắn gọn, không đứt chữ trên điện thoại (`<= 55` ký tự), giữ nguyên lời hứa `PACKAGING-LOCKED` (`SRC-609`).

---

## 1. YouTube Shorts (`YouTube Studio > Create > Upload videos`)

### 1.1. Title (Tiêu đề — `<= 55` ký tự chuẩn di động, copy-paste)

- **Phương án 1 (Ưu tiên — Bám `PACKAGING-LOCKED`, `40` ký tự):**
```text
Before the Huey: Vietnam's Flying Banana
```

- **Phương án 2 (Thử A/B — Câu hỏi hình dáng, `47` ký tự):**
```text
Why Early Vietnam Helicopters Bent Like Bananas
```

- **Phương án 3 (Thử A/B — Mốc `1961`, `42` ký tự):**
```text
Why This 1961 Chopper Looked Like a Banana
```

### 1.2. Video Description (Mô tả YouTube Shorts — đã gắn khối minh bạch `D-033` & URL `Archive.org` `HTTP 200`, copy-paste)

```text
Long before the UH-1 Huey defined the silhouette of the Vietnam War, U.S. Army helicopter companies landed in Saigon in December 1961 flying a curved, twin-rotor transport nicknamed the "Flying Banana." Why did the Piasecki H-21 Shawnee arrive first—and why had the U.S. Army withdrawn it from combat in Vietnam by June 1964?

Watch the companion full documentary on @WhereTheyStood: The Helicopters of the Vietnam War Explained.

Image: Archival U.S. Army & NARA still photography (PD-USGov, Feb 1963 flightline & Vietnam frames) and NARA/DASPO footage (PD-USGov; US National Archives 127-R-4819, CC BY 3.0), paired with a clearly labeled editorial map (Natural Earth).
Script: researched and edited independently by Where They Stood: Vietnam War from the primary archival records below.
Narration: AI voice (clearly labeled independent historical narration; does not impersonate archival recordings).
Independent educational documentary project; not affiliated with any government or military archive.

Sources & Archival Records:
1. Lt. Gen. John J. Tolson, Vietnam Studies: Airmobility, 1961-1971 (U.S. Army CMH Pub 90-4, pp. 13-14, 270): https://archive.org/details/airmobility1961100tols
2. LtCol. William R. Fails (USMC), Marines and Helicopters, 1962-1973 (HQ USMC, ch. 2, pp. 28-34): https://archive.org/details/MarinesAndHelicopters1962-1973
3. Peter Dorland & James Nanney, Dust Off: Army Aeromedical Evacuation in Vietnam (CMH Pub 90-28-1, p. 68): https://archive.org/details/CMHPub90-28
4. Photography & Film Credits: U.S. Army 57th Helicopter Co. (Feb 1, 1963); SP5 Charles E. Sparrow / NARA 111-CCV-100-CC22653 (Feb 21, 1963); U.S. Army / DASPO 1040VI1524; NARA ARC 31818 / 111-LC-52590; SP5 Austin / NARA (Ca Mau, July 1971); U.S. Army (Hill 680) — Public Domain. USMC footage 127-R-4819 (Oct 1967, CC BY 3.0).
Map data: Natural Earth (illustrative deployment context only).

#VietnamWar #MilitaryHistory #AviationHistory #HelicopterHistory #WhereTheyStood #HistoryShorts
```

### 1.3. Tags (`Show more > Tags` — tên riêng, từ khóa tra cứu & biến thể dễ gõ nhầm, copy-paste)

```text
Piasecki H-21, H21 Shawnee, Flying Banana helicopter, UH-1 Huey, Vietnam War helicopters, US Army airmobility, Chinook helicopter, Cobra helicopter, Skycrane helicopter, Where They Stood
```

### 1.4. Các ô chọn nhanh trong YouTube Studio (`Platform-Settings.md` `CH-5`)

| Ô cài đặt | Giá trị chọn |
| :--- | :--- |
| **Thumbnail / Shorts Frame** | Chọn ảnh bìa từ [`photo-set/cover_9x16.jpg`](photo-set/cover_9x16.jpg) (hoặc chốt khung giây `0:08` có chữ *Flying Banana*) |
| **Playlists** | Chọn `Where They Stood: Military Encyclopedia` (nếu đã tạo playlist) hoặc để trống |
| **Audience** | **No, it's not made for kids** |
| **Paid promotion** | **Không tích** |
| **Altered content** | **No** theo `Platform-Settings.md` (`CH-5`): toàn bộ ảnh/phim đều là tư liệu lịch sử thật + bản đồ đồ họa phẳng (không có cảnh giả lập giống thật); giọng đọc AI đã ghi minh bạch trong Description và Research Notes. *(Nếu Owner muốn tích cẩn trọng theo chính sách giọng tổng hợp của YouTube thì báo lại để đồng bộ `CH-5`.)* |
| **Language & Captions Certification** | Video language: **English** · Title & description language: **English** · Caption certification: **This content has never aired on television in the U.S.** |
| **Category** | **Education** |
| **Comments** | **On** · Moderation: **Hold potentially inappropriate comments for review** (`CH-4` / `CH-5`) |
| **Video elements > Subtitles** | Bấm **Add** $\rightarrow$ **Upload file** $\rightarrow$ **With timing** $\rightarrow$ tải [`before-the-huey-vietnams-flying-banana-short_CC_youtube.srt`](../../../produce/VP-044_short_en/build/before-the-huey-vietnams-flying-banana-short_CC_youtube.srt) |
| **Visibility & Check** | Tải **Private** $\rightarrow$ đợi YouTube Studio báo **Checks: No issues found (Copyright / Restrictions)** $\rightarrow$ xem lại bằng điện thoại (hình, tiếng, vùng che nút UI) $\rightarrow$ chuyển **Public** (lưu ý `Related Video` gắn trỏ sang bản dài sau khi `VP-045_en` lên sóng). |

### 1.5. Pinned Comment trên YouTube Shorts (Đoạn 1 hỏi gợi nhớ `AX-9` + Đoạn 2 nguồn & giới hạn `AX-8`, copy-paste)

```text
Notice those twin tandem rotors spin at opposite ends of the fuselage—most films only show the Huey silhouette, so did you recognize the "Flying Banana" first or only know the Huey?

Sources: Lt. Gen. John J. Tolson, Vietnam Studies: Airmobility, 1961-1971 (U.S. Army CMH Pub 90-4); LtCol. William R. Fails, Marines and Helicopters, 1962-1973 (HQ USMC); Peter Dorland & James Nanney, Dust Off (U.S. Army CMH Pub 90-28-1); U.S. Army & NARA photography/footage (Public Domain and USMC 127-R-4819, CC BY 3.0).
What the records say: Two U.S. Army H-21C Shawnee companies landed at Saigon in December 1961; piston engines lost power in tropical heat while the Huey's lighter turbine delivered superior power-to-weight, and the U.S. Army withdrew the H-21 from Vietnam combat by June 1964. (The flightline photo on screen is dated Feb 1963 and labeled separate from the Dec 1961 arrival.)
What we don't know: Tropical heat stressed piston power output, not the helicopter's curved fuselage shape, and was one operational limitation rather than the sole mechanical or logistics reason for its 1964 retirement.
Spotted an error? Reply here — we correct it and note the change.
```

---

## 2. Facebook Reels (`Page: Where They Stood: Vietnam War > Create Reel`)

### 2.1. Caption / Description (Dòng 1 **`81/90` ký tự** trước `...more` để không che phụ đề `AX-1 / D-029`, copy-paste)

```text
Why did U.S. Army troops in 1961 fly a curved "Flying Banana" before the Huey?

Image: Archival U.S. Army & NARA photography and film (PD-USGov; NARA 127-R-4819, CC BY 3.0) with an editorial map (Natural Earth).
Script: researched and edited by Where They Stood: Vietnam War (U.S. Army CMH Pub 90-4 & 90-28-1; HQ USMC historical records).
Narration: AI voice.

#VietnamWar #AviationHistory #MilitaryHistory #WhereTheyStood #HistoryReels
```

### 2.2. Các ô chọn trên Facebook Reels (`Validation-Strategy.md`, `Platform-Settings.md`)

| Mục cài đặt | Giá trị chọn |
| :--- | :--- |
| **Tệp tải lên** | Tải trực tiếp file gốc sạch watermark (`before-the-huey-vietnams-flying-banana-short.mkv` hoặc bản `.mp4` copy cùng `sha256` luồng video/audio) |
| **Ảnh bìa (Cover)** | Chọn [`photo-set/cover_9x16.jpg`](photo-set/cover_9x16.jpg) (khung `t = 8.00 s` sạch chữ) |
| **Chế độ kiểm trước khi đăng** | Lưu nháp / riêng tư xem lại trên điện thoại (kiểm soát khung cắt giao diện Reels ở vùng đáy và cột nút phải), rồi bật **Public** |

### 2.3. Pinned Comment trên Facebook Reels (Tách 2 đoạn `AX-9` + `AX-8`, copy-paste)

```text
Notice those twin tandem rotors spin at opposite ends of the fuselage—most films only show the Huey silhouette, so did you recognize the "Flying Banana" first or only know the Huey?

Sources: Lt. Gen. John J. Tolson, Vietnam Studies: Airmobility, 1961-1971 (U.S. Army CMH Pub 90-4); LtCol. William R. Fails, Marines and Helicopters, 1962-1973 (HQ USMC); Peter Dorland & James Nanney, Dust Off (U.S. Army CMH Pub 90-28-1); U.S. Army & NARA archival imagery (Public Domain & CC BY 3.0).
What the records say: Two U.S. Army H-21C companies arrived in Saigon in Dec 1961; tropical heat penalized heavy piston engines compared to the UH-1 Huey's lighter turbine, and the Army withdrew the H-21 from Vietnam combat by June 1964 (with the Feb 1963 flightline photograph labeled separate from 1961).
What we don't know: Climate strained piston lift capability rather than shaping the banana fuselage itself, and was not the sole factor behind its 1964 withdrawal.
Spotted an error? Reply here — we correct it and note the change.
```

---

## 3. Lưu ý Nhịp đăng & Đọc số liệu (`D-038`, `Validation-Strategy.md`)

- **Nhịp đăng (`D-038`):** Giữ nhịp đều khoảng **3 video/tuần**, đăng chéo cùng ngày trên cả YouTube Shorts và Facebook Reels cùng một khung giờ cố định theo giờ Việt Nam để giữ công bằng khi so sánh `KPI-1..KPI-6`.
- **Không quảng cáo trả phí (`PM-14`):** Không bật Boost / Promote trước khi xong kiểm bản quyền Private và có quyết định ngân sách riêng của Owner.
- **Đọc số liệu đầu tiên (`read-channel-results`):** Đúng **7 ngày sau giờ đăng** (`24h` theo dõi nhanh, mốc chính đọc ở `7 ngày`), ghi link công khai, số phút đăng thực tế (`KPI-7`) và ảnh chụp thông báo bản quyền ban đầu vào [`Results.md`](../../../Results.md).
