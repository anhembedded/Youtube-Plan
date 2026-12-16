# Gói Xuất bản Video (Publishing Package — Short 9:16)

| Trường | Giá trị |
| :--- | :--- |
| **Video** | `AMN-13`, `EP-06` Short — *The Strange Story of the M50 Ontos in Vietnam* ([`05_SCRIPT.md`](../05_SCRIPT.md) `v1.0`) |
| **Kịch bản & Nguồn gốc** | [`05_SCRIPT.md`](../05_SCRIPT.md) (`v1.0`) · [`02_SOURCE_DOSSIER.md`](../../../02_SOURCE_DOSSIER.md) (`v1.1`) · [`08_FINAL_QC.md`](../08_FINAL_QC.md) (`🟡 Chờ Owner kiểm HG-3`) |
| **Quy chuẩn áp dụng** | [`Platform-Settings.md`](../../../../../Channel/Platform-Settings.md) (`CH-5`), [`Editorial-and-Trust.md`](../../../../../Channel/Editorial-and-Trust.md) (`CH-9`, `CH-10`), `D-012 / D-033 / D-038 / D-046 / D-088 / D-185` |
| Trạng thái đăng | Chưa đăng — Đã dựng `--quality final` `VP-041_en` (`sha256_12: 06cb26b68e16`), chờ Owner kiểm điện thoại ở 🔴 HG-3 rồi tải Private |
| **Bước tiếp theo** | Owner kiểm bản dựng `.mkv` (`9:16`) trên điện thoại & duyệt `🔴 HG-3` tại [`08_FINAL_QC.md`](../08_FINAL_QC.md), sau đó tải **Private** lên YouTube Shorts (§1) & Facebook Reels (§2), kiểm quét `Content ID` rồi mới chuyển **Public** và ghi link + số phút (`KPI-7`) vào [`Results.md`](../../../Results.md). |

## At a glance — Tệp tải lên & Kiểm chứng kỹ thuật (`VP-041_en`)

| Hạng mục | Tệp khóa (`06cb26b68e16`) | Thông số đo thực tế (`08_FINAL_QC.md`) |
| :--- | :--- | :--- |
| **Video chuẩn (`.mkv`, ưu tiên tải YouTube `D-185`)** | [`VP-041_en`](../../../produce/VP-041_en/project.json) $\rightarrow$ `produce/VP-041_en/build/tanks-and-armored-vehicles-of-vietnam-war.mkv` | `1080×1920` (`9:16`), `30 fps`, `58.80 s` (`1,764` frames), `10.33 MiB`, `sha256_12: 06cb26b68e16`, `c2pa = 0`, `-14.2 LUFS / -1.1 dBTP` |
| **Phụ đề rời YouTube (`.srt`)** | `produce/VP-041_en/build/tanks-and-armored-vehicles-of-vietnam-war_CC_youtube.srt` | `24` cues `TX-1..4 PASS`, soft track `subrip eng default=0 forced=0` (`d910e6688a15`, `D-185`) |
| **Ảnh bìa dọc `9:16` (`.jpg`)** | [`cover_9x16.jpg`](cover_9x16.jpg) & [`photo-set/cover_9x16.jpg`](../../../photo-set/cover_9x16.jpg) | `1080×1920`, nền ảnh `VA-10` màu 1967 trong vùng vàng `20–65%`, chữ **`M50 Ontos / Six 106mm Rifles · Hue 1968`**, đáy `28%` thoáng sạch |
| **Nền tảng mục tiêu (`D-046`)** | **1.** YouTube Shorts · **2.** Facebook Reels | TikTok đã loại theo `D-046`; chỉ tải file sạch không watermark nền tảng khác |
| **Biến đổi cần ghi nhận (`PM-9`)** | Tập #06 (*EP-06*) Short phễu (`D-088`) | `Profile A Short`, `58.80 s`, `Chuck Miller · eleven_v4`, bản đồ Huế Natural Earth 3 stage (`D-147`), `5` clip lưu trữ + ảnh Huế Citadel (`VA-24`) & kíp xe (`VA-25`) |

---

## 0. Bảng đối chiếu nội bộ cho bình luận nguồn & Benchmark thị trường (`D-053`, `PM-12`, `PM-15` — KHÔNG copy-paste khối này để đăng)

*Lưu ý (`D-053` / `PM-12`): Đoạn 2 của bình luận ghim bên dưới (`§1.5`, `§2.3`) chỉ dùng tên đầy đủ của sử liệu và lưu trữ công khai — tuyệt đối **không** chứa mã `F-n`, `SRC-n`, `VA-n`, `VF-n` hay URL; đường dẫn Archive.org & Wikimedia Commons (`HTTP 200`) nằm trong Mô tả YouTube (`§1.2`) và [`Episode-Research-Notes.md`](Episode-Research-Notes.md).*

| Dòng trong bình luận ghim | `F-n` / `I-n` kịch bản | Nguồn đối chứng & mã nội bộ (`SRC-n`) |
| :--- | :---: | :--- |
| U.S. Marines fielded the six-gun 106mm M50 Ontos in anti-tank battalions before shrinking them to companies in Dec 1967, then relied on Ontos at Hue (Feb 1968) to open routes through masonry walls despite heavy crew casualties | `F-09`, `I-04` | Jack Shulimson et al., *U.S. Marines in Vietnam: The Defining Year, 1968* (HQ USMC, 1997, ch. 10 pp. 187, 190, 202 — `SRC-620`) & *The Landing and the Buildup, 1965* (`SRC-621`) |
| American units rarely engaged enemy tanks and the Ontos's combat role shifted to close infantry support; the popular `"The Thing"` label is omitted where unconfirmed in cited official Marine histories | `I-04`, `U-02`, `H-03` | Tổng hợp đối chiếu từ `SRC-562`, `SRC-620`, `SRC-621` |

Dữ kiện F-n có nói trong lời đọc mà không vào bình luận: không có.

### Benchmark YouTube trực tiếp (`PM-15`, đo `youtube_search.py` `2026-12-16`, `hl=en&gl=US`)

| Truy vấn / Video tiêu biểu (`m50 ontos vietnam war`) | Kênh | Thời lượng | Lượt xem | Nhận xét khác biệt (*Minimum Necessary Differentiation*) |
| :--- | :--- | :---: | ---: | :--- |
| *BAZOOKA TANK - M50 Ontos - "The Thing"* (`BnNI5ZE-Cz4`) | `The Fat Electrician` | `7:12` | `2,177,028` | Kể chuyện hài dạng giải trí nhanh `7:12`, gán `"Bazooka Tank"` / `"The Thing"`; không làm Shorts tài liệu kiểm chứng |
| *The Multi-Gun Beast that Saved Marines from Total Annihilation* (`xTQDWxjDbxs`) | `Dark Docs` | `13:41` | `732,296` | Bản dài `13:41` kịch tính chiến đấu; chưa có bản `9:16` gọn bám sử liệu chính thống |
| *The Most Marine Corps THING Ever \| M50 Ontos* (`X9bVoJQU8kE`) | `Tactically Acquired` | `57:15` | `168,034` | Podcast dài gần 1 giờ; không phù hợp khám phá feed dọc |
| *M-50 Ontos in Vietnam* (`OUpl4vf5juA`) | `TenRing Gaming` | `1:26` | `132,120` | Tư liệu thô trích đoạn cũ, không tường thuật nguồn hay phụ đề di động |
| *The Ontos: Vietnam's Most Dangerous Little Tank* (`J_eHmjHnNBw`) | `Pepperbox TV` | `10:51` | `51,742` | Gọi là `"Little Tank"`; định hướng hoàn toàn khác chuẩn chính xác lịch sử của kênh |

- **Kết luận định vị (`Search + Shorts Feed`):** Nhóm video về M50 Ontos trên YouTube đa phần dài `7–57` phút và thường lặp lại cách gọi `"Little Tank"` hoặc `"The Thing"`. Tiêu đề **`The Strange Story of the M50 Ontos in Vietnam`** (`46` ký tự, `<= 55` ký tự chuẩn di động) mở tò mò trung thực, giữ đúng cam kết `PACKAGING-LOCKED` và tránh hoàn toàn hai từ cấm.

---

## 1. YouTube Shorts (`YouTube Studio > Create > Upload videos`)

### 1.1. Title (Tiêu đề — `<= 55` ký tự chuẩn di động, copy-paste)

- **Phương án 1 (Ưu tiên — Bám `PACKAGING-LOCKED`, `46` ký tự):**
```text
The Strange Story of the M50 Ontos in Vietnam
```

- **Phương án 2 (Thử A/B — Giới thiệu trực diện, `37` ký tự):**
```text
Vietnam War Armor: Meet the M50 Ontos
```

- **Phương án 3 (Thử A/B — Câu hỏi bước ngoặt Huế, `41` ký tự):**
```text
Why Marines Sent the 6-Gun Ontos Into Hue
```

### 1.2. Video Description (Mô tả YouTube Shorts — đã gắn khối minh bạch `D-033` & URL `HTTP 200`, copy-paste)

```text
Six 106mm recoilless rifles mounted on a small tracked hull—the U.S. Marine Corps built anti-tank battalions around the M50 Ontos. Yet in Vietnam, Marines rarely ran into enemy tanks. How did a specialized tank hunter end up clearing masonry walls beside infantry in Hue during February 1968?

Watch the companion full documentary on @WhereTheyStood: The Tanks and Armored Vehicles of the Vietnam War.

Image: Archival U.S. DoD / NARA film (ARC 28715, 1962 demonstration; U.S. Army PIN 27007 & PIN 30249, Public Domain), archival USMC photography (Vietnam 1967, Hue Citadel Feb 1968, and NARA ARC 532456, Public Domain; USMC Archives Feb 1968, CC BY 2.0), and museum photography (J. Schierbecker 2023, CC BY-SA 4.0), paired with an editorial map (Natural Earth).
Script: researched and edited independently by Where They Stood: Vietnam War from official U.S. Marine Corps and U.S. Army historical records.
Narration: AI voice (clearly labeled independent historical narration; does not impersonate archival recordings).
Independent educational documentary project; not affiliated with any government or military archive.

Sources & Archival Records:
1. Jack Shulimson et al., U.S. Marines in Vietnam: The Defining Year, 1968 (HQ USMC, pp. 187, 190, 202): https://archive.org/details/USMarinesInVietnamTheDefiningYear1968
2. Jack Shulimson & Maj. Charles M. Johnson, U.S. Marines in Vietnam: The Landing and the Buildup, 1965 (HQ USMC): https://archive.org/details/TheLandingAndTheBuildup
3. Gen. Donn A. Starry, Mounted Combat in Vietnam (U.S. Army CMH Pub 90-17-1): https://archive.org/details/DTIC_ADA093888
4. Archival Film & Photography Credits: NARA / DoD ARC 28715 (1962 Demo, PD); U.S. DoD PIN 27007 (1966) & PIN 30249 (1969, PD); Pfc. Kenneth L. Fuller (1967, PD); USMC 1/5 Marines, Hue Citadel (Feb 1968, PD); NARA ARC 532456 (Hue, Feb 23, 1968, PD); USMC Archives COLL/4932 (Hue Feb 1968, CC BY 2.0); J. Schierbecker, U.S. Army Armor & Cavalry Collection (2023, CC BY-SA 4.0).
Map data: Natural Earth (illustrative orientation only).

Full claim-to-source ledger and evidence limits live in our Episode Research Notes.

#VietnamWar #MilitaryHistory #M50Ontos #ArmoredVehicles #WhereTheyStood #HistoryShorts
```

### 1.3. Tags (`Show more > Tags` — copy-paste)

```text
M50 Ontos, Ontos tank Vietnam, six gun tank Vietnam, USMC Hue 1968, Battle of Hue armor, Vietnam War tanks, armored vehicles Vietnam War, Stanley Hughes Hue, recoilless rifle tracked vehicle, Where They Stood
```

### 1.4. Các ô chọn nhanh trong YouTube Studio (`Platform-Settings.md` `CH-5`)

| Ô cài đặt | Giá trị chọn |
| :--- | :--- |
| **Thumbnail / Shorts Frame** | Chọn ảnh bìa [`cover_9x16.jpg`](cover_9x16.jpg) (hoặc chốt khung `0:05` hiện rõ `M50 Ontos` 6 nòng màu `1967`) |
| **Playlists** | Thêm vào `Where They Stood: Military Encyclopedia` |
| **Audience** | **No, it's not made for kids** |
| **Paid promotion** | **Không tích** |
| **Altered content** | **No** theo `Platform-Settings.md` (`CH-5` — `0` ảnh giả lập giống thật; 100% ảnh/phim lịch sử thật + bản đồ đồ họa phẳng; giọng đọc AI ghi minh bạch trong Mô tả & Research Notes) |
| **Language & Captions Certification** | Video language: **English** · Title & description language: **English** · Caption certification: **This content has never aired on television in the U.S.** |
| **Category / Comments** | **Education** · Comments: **On** · **Hold potentially inappropriate comments for review** |
| **Video elements > Subtitles** | Bấm **Add** $\rightarrow$ **Upload file** $\rightarrow$ **With timing** $\rightarrow$ tải `produce/VP-041_en/build/tanks-and-armored-vehicles-of-vietnam-war_CC_youtube.srt` |
| **Visibility & Check** | Tải **Private** $\rightarrow$ chờ xong **Checks (`Copyright / Restrictions`)** (`PM-13`) $\rightarrow$ xem lại trên điện thoại thật $\rightarrow$ chuyển **Public** (gắn `Related Video` trỏ về bản dài `VP-042_en` ngay khi cùng công khai) |

### 1.5. Pinned Comment trên YouTube Shorts (`AX-9` + `AX-8` D-053 sạch mã nội bộ, copy-paste)

```text
Wait until around 0:31 when the scene shifts from the 1962 demo field to Hue's Citadel walls—did you realize how cramped those urban streets really were for a six-gun anti-tank vehicle?

Sources: Jack Shulimson et al., U.S. Marines in Vietnam: The Defining Year, 1968 (HQ USMC, ch. 10, pp. 187, 190, 202); Jack Shulimson & Maj. Charles M. Johnson, U.S. Marines in Vietnam: The Landing and the Buildup, 1965 (HQ USMC); U.S. DoD / NARA & USMC archival film and photography (Public Domain, CC BY 2.0, CC BY-SA 4.0).
What the records say: The U.S. Marine Corps organized anti-tank battalions around the six-106mm-gun M50 Ontos, shrank them to companies by late 1967 as tank encounters stayed rare, and relied heavily on the Ontos during the February 1968 street fighting in Hue—where Col. Stanley Hughes noted its role opening routes through masonry walls alongside heavy crew losses. (Opening motion footage is a 1962 U.S. DoD demonstration, labeled on screen separately from Vietnam 1967–1968.)
What we don't know: Accessible Marine Corps histories document its tactical shift and crew casualties in Hue rather than treating any single design trade-off as the sole reason troops valued or lost it there, and do not substantiate some popular postwar nicknames.
Spotted an error? Reply here — we correct it and note the change.
```

---

## 2. Facebook Reels (`Page: Where They Stood: Vietnam War > Create Reel`)

### 2.1. Caption / Description (Dòng 1 **`76/90` ký tự** trước `...more` theo `AX-1 / D-029`, copy-paste)

```text
Why did Marines send a six-gun tank hunter into the street fighting at Hue?

Image: Archival U.S. DoD / NARA film & photography (PD-USGov; USMC Archives Feb 1968, CC BY 2.0; J. Schierbecker 2023, CC BY-SA 4.0) with an editorial map (Natural Earth).
Script: researched and edited by Where They Stood: Vietnam War (HQ USMC History, 1965 & 1968; U.S. Army CMH Pub 90-17-1).
Narration: AI voice.

#VietnamWar #MilitaryHistory #M50Ontos #WhereTheyStood #HistoryReels
```

### 2.2. Các ô chọn trên Facebook Reels (`Validation-Strategy.md`, `Platform-Settings.md`)

| Mục cài đặt | Giá trị chọn |
| :--- | :--- |
| **Tệp tải lên** | Tải trực tiếp file sạch gốc `produce/VP-041_en/build/tanks-and-armored-vehicles-of-vietnam-war.mkv` (hoặc xuất remux `.mp4` cùng luồng gốc nếu trình duyệt Reels yêu cầu đuôi `.mp4`, không gắn watermark) |
| **Ảnh bìa (Cover)** | Chọn [`cover_9x16.jpg`](cover_9x16.jpg) |
| **Chế độ kiểm trước khi đăng** | Lưu nháp / riêng tư xem trên điện thoại (kiểm tra vùng nút Like/Comment phải và dòng mô tả đáy) trước khi chuyển **Public** |

### 2.3. Pinned Comment trên Facebook Reels (`AX-9` + `AX-8` sạch mã nội bộ, copy-paste)

```text
Wait until around 0:31 when the scene shifts from the 1962 demo field to Hue's Citadel walls—did you realize how cramped those urban streets really were for a six-gun anti-tank vehicle?

Sources: Jack Shulimson et al., U.S. Marines in Vietnam: The Defining Year, 1968 (HQ USMC); Jack Shulimson & Maj. Charles M. Johnson, The Landing and the Buildup, 1965 (HQ USMC); U.S. DoD / NARA & USMC archival film and photography (Public Domain, CC BY 2.0, CC BY-SA 4.0).
What the records say: Marine anti-tank battalions built around the six-gun M50 Ontos shrank to companies by late 1967, then adapted to infantry support along Hue's masonry streets in Feb 1968 despite heavy crew losses. Opening footage is clearly labeled on screen as a 1962 U.S. demonstration.
What we don't know: Official records document its role change and losses in Hue rather than attributing its value or casualties to any single engineering flaw.
Spotted an error? Reply here — we correct it and note the change.
```

---

## 3. Lưu ý Nhịp đăng & Đọc số liệu (`D-038`, `Validation-Strategy.md`)

- **Nhịp đăng (`D-038`):** Giữ nhịp ~3 video/tuần, đăng chéo cùng ngày trên YouTube Shorts & Facebook Reels ở cùng khung giờ tối (giờ Việt Nam) để so sánh công bằng `KPI-1..KPI-6`.
- **Không quảng cáo trả phí (`PM-14`):** Chỉ xem xét sau khi sạch kiểm bản quyền Private và có quyết định ngân sách của Owner.
- **Đọc số liệu đầu tiên (`read-channel-results`):** Theo dõi mốc `24h`, chốt đọc chính thức ở **7 ngày sau giờ đăng**, ghi link công khai, phút thực hiện (`KPI-7`) và ảnh chụp Content ID vào [`Results.md`](../../../Results.md).
