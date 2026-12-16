# Gói Xuất bản Video (Publishing Package — Short 9:16)

**Revision: v1.1 — Audience-First Packaging · 2026-12-16 ([D-233](../../../../../../../Decisions/D-233_audience-first-packaging-system-standard.md)).** Owner đã duyệt sử dụng phương án packaging `v1.1` trên bản dựng `VP-041_en` (`58.80 s`, `sha256_12: 06cb26b68e16`) ngày `2026-12-16` để tải **Private** và kiểm thực tế trên điện thoại trước khi bật **Public**. Bản dựng `.mkv`, `05_SCRIPT.md`, phạm vi bằng chứng và thông số QC tại [`08_FINAL_QC.md`](../08_FINAL_QC.md) giữ nguyên 100%. Chưa tải lên hoặc chuyển Public.

| Trường | Giá trị |
| :--- | :--- |
| **Video** | `AMN-13`, `EP-06` Short — *The Strange Story of the M50 Ontos in Vietnam* (tên nội bộ/kịch bản; public title đề xuất tại §1.1) ([`05_SCRIPT.md`](../05_SCRIPT.md) `v1.0`) |
| **Kịch bản & Nguồn gốc** | [`05_SCRIPT.md`](../05_SCRIPT.md) (`v1.0`) · [`02_SOURCE_DOSSIER.md`](../../../02_SOURCE_DOSSIER.md) (`v1.1`) · [`08_FINAL_QC.md`](../08_FINAL_QC.md) (`🟡 Chờ Owner kiểm HG-3`) |
| **Quy chuẩn áp dụng** | [`Platform-Settings.md`](../../../../../Channel/Platform-Settings.md) (`CH-5`), [`Editorial-and-Trust.md`](../../../../../Channel/Editorial-and-Trust.md) (`CH-9`, `CH-10`), `D-012 / D-033 / D-038 / D-046 / D-088 / D-185 / D-233` |
| Trạng thái đăng | Chưa đăng — Owner đã duyệt gói `v1.1` trên `VP-041_en` (`sha256_12: 06cb26b68e16`, `2026-12-16`); sẵn sàng tải **Private** để kiểm `Content ID` & xem trên điện thoại trước khi **Public** |
| **Bước tiếp theo** | Owner kiểm bản dựng `.mkv` (`9:16`) trên điện thoại, chốt title/cover v1.1 hoặc giữ title đã khóa & duyệt `🔴 HG-3` tại [`08_FINAL_QC.md`](../08_FINAL_QC.md), sau đó tải **Private** lên YouTube Shorts (§1) & Facebook Reels (§2), kiểm quét `Content ID` rồi mới chuyển **Public** và ghi link + số phút (`KPI-7`) vào [`Results.md`](../../../Results.md). |

## At a glance — Tệp tải lên & Kiểm chứng kỹ thuật (`VP-041_en`)

| Hạng mục | Tệp khóa (`06cb26b68e16`) | Thông số đo thực tế (`08_FINAL_QC.md`) |
| :--- | :--- | :--- |
| **Video chuẩn (`.mkv`, ưu tiên tải YouTube `D-185`)** | [`VP-041_en`](../../../produce/VP-041_en/project.json) $\rightarrow$ `produce/VP-041_en/build/tanks-and-armored-vehicles-of-vietnam-war.mkv` | `1080×1920` (`9:16`), `30 fps`, `58.80 s` (`1,764` frames), `10.33 MiB`, `sha256_12: 06cb26b68e16`, `c2pa = 0`, `-14.2 LUFS / -1.1 dBTP` |
| **Phụ đề rời YouTube (`.srt`)** | `produce/VP-041_en/build/tanks-and-armored-vehicles-of-vietnam-war_CC_youtube.srt` | `24` cues `TX-1..4 PASS`, soft track `subrip eng default=0 forced=0` (`d910e6688a15`, `D-185`) |
| **Ảnh bìa dọc `9:16` (`.jpg`)** | [`cover_9x16.jpg`](cover_9x16.jpg) & [`photo-set/cover_9x16.jpg`](../../../photo-set/cover_9x16.jpg) *(dự phòng: [`cover_9x16_alt_built.jpg`](../../../photo-set/cover_9x16_alt_built.jpg))* | `1080×1920`, ảnh thật `VA-12` (`6` nòng `106mm` USMC, `0%` AI), tựa **`WHERE ARE THE TANKS?`** trong vùng vàng, đáy `26%` thoáng sạch |
| **Nền tảng mục tiêu (`D-046`)** | **1.** YouTube Shorts · **2.** Facebook Reels | TikTok đã loại theo `D-046`; chỉ tải file sạch không watermark nền tảng khác |
| **Biến đổi cần ghi nhận (`PM-9`)** | Tập #06 (*EP-06*) Short phễu (`D-088`) | `Profile A Short`, `58.80 s`, `Chuck Miller · eleven_v4`, bản đồ Huế Natural Earth 3 stage (`D-147`), `5` clip lưu trữ + ảnh Huế Citadel (`VA-24`) & kíp xe (`VA-25`) |

---

## 0. Audience Intent, Bảng đối chiếu nội bộ & Benchmark thị trường (`D-053`, `PM-12`, `PM-15`, `D-233` — KHÔNG copy-paste khối này để đăng)

*Lưu ý (`D-053` / `PM-12`): Phần nguồn của bình luận ghim bên dưới (`§1.5`, `§2.3`) chỉ dùng tên đầy đủ của sử liệu và lưu trữ công khai — tuyệt đối **không** chứa mã `F-n`, `SRC-n`, `VA-n`, `VF-n` hay URL; đường dẫn Archive.org & Wikimedia Commons (`HTTP 200` khi kiểm tại v1.0) nằm trong Mô tả YouTube (`§1.2`) và [`Episode-Research-Notes.md`](Episode-Research-Notes.md).*

| Dữ kiện nền từ gói gốc (không nhất thiết trích nguyên văn) | `F-n` / `I-n` kịch bản | Nguồn đối chứng & mã nội bộ (`SRC-n`) |
| :--- | :---: | :--- |
| U.S. Marines fielded the six-gun 106mm M50 Ontos in anti-tank battalions before shrinking them to companies in Dec 1967, then relied on Ontos at Hue (Feb 1968) to open routes through masonry walls despite heavy crew casualties | `F-09`, `I-04` | Jack Shulimson et al., *U.S. Marines in Vietnam: The Defining Year, 1968* (HQ USMC, 1997, ch. 10 pp. 187, 190, 202 — `SRC-620`) & *The Landing and the Buildup, 1965* (`SRC-621`) |
| American units rarely engaged enemy tanks and the Ontos's combat role shifted to close infantry support; the popular `"The Thing"` label is omitted where unconfirmed in cited official Marine histories | `I-04`, `U-02`, `H-03` | Tổng hợp đối chiếu từ `SRC-562`, `SRC-620`, `SRC-621` |

Dữ kiện F-n có nói trong lời đọc mà không vào bình luận: không có.

### Benchmark YouTube trực tiếp (`PM-15`, đo `youtube_search.py` `2026-12-16`, `hl=en&gl=US`)

| Truy vấn / Video tiêu biểu (`m50 ontos vietnam war`) | Kênh | Thời lượng | Lượt xem | Nhận xét khác biệt (*Minimum Necessary Differentiation*) |
| :--- | :--- | :---: | ---: | :--- |
| *BAZOOKA TANK - M50 Ontos - "The Thing"* (`BnNI5ZE-Cz4`) | `The Fat Electrician` | `7:12` | `2,177,028` | Video giải trí dài `7:12`, dùng `"Bazooka Tank"` / `"The Thing"`; khác format Short của tập này |
| *The Multi-Gun Beast that Saved Marines from Total Annihilation* (`xTQDWxjDbxs`) | `Dark Docs` | `13:41` | `732,296` | Bản dài `13:41`, title thiên kịch tính; khác format và lời hứa |
| *The Most Marine Corps THING Ever \| M50 Ontos* (`X9bVoJQU8kE`) | `Tactically Acquired` | `57:15` | `168,034` | Podcast dài gần 1 giờ; không phù hợp khám phá feed dọc |
| *M-50 Ontos in Vietnam* (`OUpl4vf5juA`) | `TenRing Gaming` | `1:26` | `132,120` | Tư liệu thô trích đoạn cũ, không tường thuật nguồn hay phụ đề di động |
| *The Ontos: Vietnam's Most Dangerous Little Tank* (`J_eHmjHnNBw`) | `Pepperbox TV` | `10:51` | `51,742` | Gọi là `"Little Tank"`; nhấn sức mạnh theo title; khác lời hứa chuyển vai trò |

### Audience-first positioning — người xem muốn biết gì? (`D-233`)

**Không bắt đầu bằng tên tập nội bộ. Bắt đầu bằng câu hỏi hoặc sự tò mò mà người xem mang theo.** Tên nội bộ vẫn phục vụ quản lý nội dung; không bắt buộc là title công khai.

| Người xem / ngữ cảnh | Câu hỏi tự nhiên trong đầu họ (EN) | Bề mặt chính / phụ | Móc nối với payoff có trong tập (`0:00–0:58`) | Bằng chứng hay `EDITORIAL HYPOTHESIS / UNMEASURED` |
| :--- | :--- | :---: | :--- | :--- |
| Người tìm hiểu khí tài Chiến tranh Việt Nam (đã biết tên Ontos) | What was the M50 Ontos used for in Vietnam? | Search | Từ tiểu đoàn chống tăng đến vai trò hỗ trợ bộ binh; trận Huế 2/1968 là ví dụ trung tâm. | `EDITORIAL HYPOTHESIS / UNMEASURED` (cụm từ tham chiếu, chưa đo volume) |
| Người lướt Shorts Feed / Reels (chưa biết tên Ontos) | Why would a tank hunter end up in a war where it rarely encountered tanks? | Shorts / Reels Feed | Nghịch lý thực tế mở từ 0–3 s, giải thích chuyển vai trò dù chịu tổn thất kíp xe. | `EDITORIAL HYPOTHESIS / UNMEASURED` |
| Người xem tiếp bản dài (`EP-06 Long`) | What other unusual armored vehicles served in the Vietnam War? | Funnel (Related Video) | Dẫn sang bản dài về xe tăng & thiết giáp sau khi Short đã tự trả lời trọn vẹn câu hỏi chính. | `EDITORIAL HYPOTHESIS / UNMEASURED` |

- **Lời hứa chính:** Hiểu M50 Ontos được dùng để làm gì ở Việt Nam, và vì sao vai trò của nó khác với mục đích chống tăng ban đầu. Không hứa giải thích cơ chế kỹ thuật chọn 6 nòng hay toàn bộ trận Huế vì kịch bản Short không đi sâu vào đó.
- **Khác biệt có thể kiểm chứng:** Kể câu chuyện chuyển vai trò bằng ảnh/phim lưu trữ và nguồn Marine Corps, ngắn gọn, không cường điệu hay hứa lố `"NO AI"` / `"real footage"`. Các lượt xem benchmark chỉ là ngữ cảnh tham chiếu cạnh tranh, không chứng minh CTR hay search volume.

---

## 1. YouTube Shorts (`YouTube Studio > Create > Upload videos`)

### 1.1. Title (Tiêu đề — mục tiêu di động `<= 55` ký tự, copy-paste)

- **Phương án A (Ưu tiên — `Search` intent + payoff rõ, `43` ký tự):**
```text
What Was the M50 Ontos Used for in Vietnam?
```
  *Lý do:* Câu hỏi tự nhiên mà người tìm khí tài có thể đặt ra; nêu rõ tên hiện vật, địa bàn và lời hứa hiểu vai trò thực tế.

- **Phương án B (Discovery — câu chuyện chuyển vai trò, `42` ký tự):**
```text
Why the M50 Ontos Changed Roles in Vietnam
```
  *Lý do:* Bám nghịch lý lịch sử, phù hợp cả người đã biết tên lẫn người muốn hiểu lý do chuyển vai trò.

- **Phương án C (`Shorts Feed` — nghịch lý dễ hiểu, hóm nhẹ, `47` ký tự):**
```text
M50 Ontos: A Tank Hunter With Few Tanks to Hunt
```
  *Lý do:* Cho người xem mới một lý do dừng lại ngay ở feed dọc; hài nhẹ từ sự đối lập thực tế, giữ chuẩn không đùa trên thương vong.

**Chốt đề xuất:** A (`43` ký tự); B và C là hai hướng dự phòng khác góc hứa, không phải kết quả đã thử nghiệm. Nếu Owner không duyệt đổi title tại `HG-3`, giữ nguyên hướng đã khóa ở v1.0.

### 1.2. Video Description (Mô tả YouTube Shorts — Benefit-First Lead + khối minh bạch `D-033`, copy-paste)

```text
What was the M50 Ontos used for in the Vietnam War? Built as a tank hunter, this unusual armored vehicle found itself in a very different kind of war. Discover how its role changed, including its place in the Battle of Hue in 1968, through archival film, photographs and Marine Corps historical records.

Want to discover the other armored vehicles of the Vietnam War? Watch The Tanks and Armored Vehicles of the Vietnam War on @WhereTheyStood.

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

#VietnamWar #M50Ontos #MilitaryHistory #ArmoredVehicles
```

### 1.3. Tags (`Show more > Tags` — copy-paste)

```text
M50 Ontos, M50 Ontos Vietnam, Ontos Vietnam War, Vietnam War armored vehicles, Vietnam War tanks, Battle of Hue 1968, US Marine Corps history, military history, Where They Stood
```

### 1.3b. Cover / thumbnail đã cập nhật & kiểm mắt (`2026-12-16` — `0%` AI)

- **Cover mặc định mới ([`cover_9x16.jpg`](cover_9x16.jpg)):** Dựng `1080×1920` từ ảnh bảo tàng thật `VA-12` (`6` nòng `106mm` thật, nhãn `MUSEUM PHOTO · USMC M50 ONTOS (6x 106MM)`), tựa đậm trắng–đỏ **`WHERE ARE THE TANKS?`**, chừa sạch `15%` trên và `26%` đáy.
- **Cover dự phòng ([`cover_9x16_alt_built.jpg`](../../../photo-set/cover_9x16_alt_built.jpg)):** Dựng `1080×1920` từ ảnh màu lưu trữ Việt Nam `1967` thật (`VA-10`, nhãn `ARCHIVAL PHOTO · VIETNAM 1967 (PD)`), tựa **`BUILT TO HUNT TANKS`**, dùng thay thế nếu Owner muốn đổi sang ảnh thực địa 1967.

### 1.4. Các ô chọn nhanh trong YouTube Studio (`Platform-Settings.md` `CH-5`)

| Ô cài đặt | Giá trị chọn |
| :--- | :--- |
| **Thumbnail / Shorts Frame** | Owner chọn cover hiện có [`cover_9x16.jpg`](cover_9x16.jpg) (hoặc chốt khung `0:05` tùy lựa chọn khả dụng trên tài khoản) |
| **Playlists** | Thêm vào `Where They Stood: Military Encyclopedia` |
| **Audience** | **No, it's not made for kids** |
| **Paid promotion** | **Không tích** |
| **Altered content** | **No** theo `Platform-Settings.md` (`CH-5` — `0` ảnh giả lập giống thật; 100% ảnh/phim lịch sử thật + bản đồ đồ họa phẳng; giọng đọc AI ghi minh bạch trong Mô tả & Research Notes — Owner kiểm lại khi tải lên) |
| **Language & Captions Certification** | Video language: **English** · Title & description language: **English** · Caption certification: **This content has never aired on television in the U.S.** |
| **Category / Comments** | **Education** · Comments: **On** · **Hold potentially inappropriate comments for review** |
| **Video elements > Subtitles** | Bấm **Add** $\rightarrow$ **Upload file** $\rightarrow$ **With timing** $\rightarrow$ tải `produce/VP-041_en/build/tanks-and-armored-vehicles-of-vietnam-war_CC_youtube.srt` |
| **Visibility & Check** | Tải **Private** $\rightarrow$ chờ xong **Checks (`Copyright / Restrictions`)** (`PM-13`) $\rightarrow$ xem lại trên điện thoại thật $\rightarrow$ chuyển **Public** (gắn `Related Video` trỏ về bản dài `VP-042_en` ngay khi cùng công khai) |

### 1.5. Pinned Comment trên YouTube Shorts (`AX-9` + `AX-8` D-053 sạch mã nội bộ, copy-paste)

```text
A tank hunter with hardly any tanks to hunt. Had you heard of the Ontos before this video?

Sources: Jack Shulimson et al., U.S. Marines in Vietnam: The Defining Year, 1968 (HQ USMC, ch. 10, pp. 187, 190, 202); Jack Shulimson & Maj. Charles M. Johnson, U.S. Marines in Vietnam: The Landing and the Buildup, 1965 (HQ USMC); U.S. DoD / NARA & USMC archival film and photography (Public Domain, CC BY 2.0, CC BY-SA 4.0).
The opening footage is from a 1962 U.S. demonstration, not combat footage from Vietnam. Official records document its role change and heavy crew casualties in Hue without attributing them to a single cause.
Spotted an error? Let us know.
```

---

## 2. Facebook Reels (`Page: Where They Stood: Vietnam War > Create Reel`)

### 2.1. Caption / Description (Dòng 1 **`64/90` ký tự** trước `...more` theo `AX-1 / D-029`, copy-paste)

```text
A tank hunter with hardly any tanks to hunt. Meet the M50 Ontos.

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
A tank hunter with hardly any tanks to hunt. Had you heard of the Ontos before this video?

Sources: Jack Shulimson et al., U.S. Marines in Vietnam: The Defining Year, 1968 (HQ USMC, ch. 10, pp. 187, 190, 202); Jack Shulimson & Maj. Charles M. Johnson, U.S. Marines in Vietnam: The Landing and the Buildup, 1965 (HQ USMC); U.S. DoD / NARA & USMC archival film and photography (Public Domain, CC BY 2.0, CC BY-SA 4.0).
The opening footage is from a 1962 U.S. demonstration, not combat footage from Vietnam. Official records document its role change and heavy crew casualties in Hue without attributing them to a single cause.
Spotted an error? Let us know.
```

---

## 3. Lưu ý Nhịp đăng & Đọc số liệu theo Bề mặt (`D-038`, `D-233`, `Validation-Strategy.md`)

- **Nhịp đăng (`D-038`):** Giữ nhịp ~3 video/tuần, đăng chéo cùng ngày trên YouTube Shorts & Facebook Reels ở cùng khung giờ tối (giờ Việt Nam) để so sánh công bằng `KPI-1..KPI-6`.
- **Không quảng cáo trả phí (`PM-14`):** Chỉ xem xét sau khi sạch kiểm bản quyền Private và có quyết định ngân sách của Owner.
- **Đọc kết quả tách theo bề mặt (`read-channel-results`):** Theo dõi mốc `24h`, chốt đọc chính thức ở **7 ngày sau giờ đăng** vào [`Results.md`](../../../Results.md):
  - **Search:** lưu cụm từ tìm kiếm thật, lưu lượng từ Search và AVD/giữ chân tương ứng; không coi lượt xem video đối thủ là search volume.
  - **Shorts Feed / Reels:** xem `Viewed vs. swiped away`, giữ chân những giây đầu, AVD / `% viewed` và tỷ lệ xem hết.
  - **Browse / Suggested & Funnel:** đọc impressions/CTR nếu có bề mặt hiển thị thumbnail và đếm chuyển tiếp sang bản dài `VP-042_en`; ghi **`PENDING`** nếu thiếu mẫu và **không** gộp thay đổi tiêu đề tuần tự thành thử nghiệm A/B ngẫu nhiên.

## 4. Checklist Kiểm tra trước HG-3 (`D-233`)

- [x] Xác định `Intent` Search và Shorts Feed riêng; câu hỏi khán giả khớp payoff trong phạm vi gói gốc (`0:00–0:58`).
- [x] Đề xuất 3 title khác góc thật sự (`43 / 42 / 47` ký tự), Benefit-First Description và Pinned Comment tự nhiên; giữ nguyên nguồn và disclosure.
- [x] Owner duyệt thay title/copy v1.1 (hoặc giữ bản v1.0 đã khóa) trên bản dựng `58.80 s` (`sha256_12: 06cb26b68e16`) tại 🔴 `HG-3` *(Owner duyệt trong chat `2026-12-16`)*.
- [ ] Tải bản **Private**, kiểm quét `Content ID` (`PM-13`), xem cover/chữ trên điện thoại thật (`PM-7`), kiểm link `HTTP 200` và setting Studio thực tế trước khi chuyển **Public**; sau đó ghi link và phút (`KPI-7`) vào [`Results.md`](../../../Results.md).

- **Phạm vi revision v1.1 (`D-233`):** Đã ghi nhận Owner duyệt phương án đóng gói `v1.1` trên `VP-041_en` (`sha256_12: 06cb26b68e16`), giữ nguyên `05_SCRIPT.md` (`58.80 s`), `02_SOURCE_DOSSIER.md` và thông số QC tại [`08_FINAL_QC.md`](../08_FINAL_QC.md). Vẫn giữ nguyên các ô kiểm trên điện thoại thật sau khi tải **Private** và trạng thái chưa đăng cho tới khi Owner xác nhận sau upload.
