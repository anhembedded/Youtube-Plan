# Gói Xuất bản Video (Publishing Package — Long 16:9)

- **ARTIFACT_VERSION:** `1.1` — Packaging & Release Integrity Pass · `2026-12-16`

| Trường | Giá trị |
| :--- | :--- |
| **Video** | `AMN-13`, `EP-03` Long — *The Helicopters of the Vietnam War Explained* ([`05_SCRIPT.md`](../05_SCRIPT.md) `v1.3`) |
| **Kịch bản & Nguồn gốc** | [`05_SCRIPT.md`](../05_SCRIPT.md) (`v1.3`) · [`02_SOURCE_DOSSIER.md`](../../../02_SOURCE_DOSSIER.md) · [`08_FINAL_QC.md`](../08_FINAL_QC.md) (`🟡 Chờ Owner kiểm HG-3`) |
| **Quy chuẩn áp dụng** | [`Platform-Settings.md`](../../../../../Channel/Platform-Settings.md) (`CH-5`), [`Editorial-and-Trust.md`](../../../../../Channel/Editorial-and-Trust.md) (`CH-9`, `CH-10`), `D-012 / D-033 / D-038 / D-046 / D-133 / D-185` |
| Trạng thái đăng | Chưa đăng — Đang hoàn thiện nghiệm thu bản dựng `VP-045_en` (chờ Owner kiểm trên màn hình điện thoại / PC ở HG-3) |
| **Bước tiếp theo** | Owner kiểm bản dựng `.mkv` / `.mp4` (`16:9`, bật/tắt phụ đề `.srt`) & chốt bộ Thumbnail (`1920×1080` ảnh thật sẵn có vs bản AI đề xuất), duyệt `🔴 HG-3` trong [`08_FINAL_QC.md`](../08_FINAL_QC.md), sau đó tải **Private** lên **YouTube** theo mục `§1`, kiểm tra `Content ID`, xem lại trên điện thoại rồi mới chuyển **Public** và ghi link + số phút (`KPI-7`) vào [`Results.md`](../../../Results.md). |

---

## At a glance — Tệp tải lên & Kiểm chứng kỹ thuật (`VP-045_en`)

| Hạng mục | Tệp khóa (`9ec20332b818`) | Thông số đo thực tế (`08_FINAL_QC.md`) |
| :--- | :--- | :--- |
| **Video chuẩn (`.mkv`, ưu tiên tải YouTube `D-185`)** | [`VP-045_en`](../../../produce/VP-045_en/project.json) $\rightarrow$ `produce/VP-045_en/build/the-helicopters-of-the-vietnam-war-explained.mkv` | `1920×1080` (`16:9`), `30 fps`, `457.333 s` (`07:37`), `80.79 MiB` (`84,716,700` bytes), `sha256_12: 9ec20332b818`, `-14.7 LUFS / -1.2 dBTP` |
| **Phụ đề mềm tích hợp + tệp `.srt` dự phòng** | `produce/VP-045_en/build/the-helicopters-of-the-vietnam-war-explained.mkv` & `.srt` | Soft track `subrip` (`D-185`), `126` cues khớp `00:00:01–00:07:20`, ảnh video sạch `0` chữ phụ đề đốt cứng |
| **3 biến thể Thumbnail `16:9` (*Test & Compare*, `1920×1080`)** | [`thumbnail_1_fleet-shapes.jpg`](thumbnail_1_fleet-shapes.jpg) (ưu tiên -> [`thumbnail_16x9.jpg`](thumbnail_16x9.jpg)), [`thumbnail_2_skycrane-no-cabin.jpg`](thumbnail_2_skycrane-no-cabin.jpg), [`thumbnail_3_two-skies-chinook-mi6.jpg`](thumbnail_3_two-skies-chinook-mi6.jpg) | Bản sao đồng bộ tại [`../../../photo-set/`](../../../photo-set/); tranh minh họa biên tập (`T8`) dựng theo ảnh tư liệu `VA-05/14/17/24/25/29/31/32` theo ủy quyền của Owner (`2026-12-16`), `1920×1080` (`< 620 KiB`), góc dưới phải sạch dấu hiệu & thoáng cho nhãn `7:37` |
| **Nền tảng mục tiêu (`D-012`, `D-046`)** | **YouTube Long-form (`Where They Stood`)** | Bản dài `16:9` đăng trực tiếp trên kênh YouTube chính thức; liên kết chéo với phễu Short `VP-044_short_en` |
| **Biến đổi cần ghi nhận (`PM-9`)** | Tập #03 (*EP-03*) của Trụ cột `01 · Military Encyclopedia` | Bản đồ chia đôi 50/50 + phim `VF-11..VF-17`, bảng `S14a` `UH-1D` vs `UH-1H`, giọng `Chuck Miller` `eleven_v4` `v1.3` (`Take 3 [solemnly]` ở `T47` & `T51`), Natural Runtime `07:37` |

---

## 0. Bảng đối chiếu nội bộ cho bình luận nguồn & Benchmark thị trường (`D-053`, `PM-12`, `PM-15` — KHÔNG copy-paste khối này để đăng)

*Lưu ý (`D-053` / `PM-12`): Đoạn 2 của bình luận ghim (`§1.5`) ghi tên đầy đủ các sử liệu, báo cáo giải mật, lưu trữ Việt Nam và nguồn ảnh bảo tàng công khai — tuyệt đối **không** chứa mã nội bộ (`F-n`, `SRC-n`, `VA-n`) hay URL; liên kết Archive.org và bài viết đầy đủ đặt riêng ở phần Mô tả YouTube (`§1.2`).*

| Tuyên bố trong bình luận ghim & video | `F-n` / `I-n` / `U-n` kịch bản | Nguồn gốc đối chứng & Mã nội bộ (`SRC-n`) |
| :--- | :---: | :--- |
| Two U.S. Army H-21C Shawnee companies arrived at Saigon in Dec 1961 (`USNS Core`); the Army withdrew the H-21 from Vietnam combat by June 1964 | `F-01` | LtGen. John J. Tolson, *Vietnam Studies: Airmobility, 1961–1971* (`CMH Pub 90-4`, ch. I pp. 13–14, App. p. 270 — `SRC-563`) |
| Marine `UH-34D` Choctaws arrived at Soc Trang in Apr 1962 (`HMM-362`), outlasted tropical heat constraints through Aug 1969, and 24 were transferred to RVNAF (`Jun 1964`) | `F-02` | LtCol. William R. Fails, *Marines and Helicopters, 1962–1973* (ch. 2 pp. 28–34, ch. 10 pp. 127, 188 — `SRC-612`) |
| `UH-1` gas turbine shifted power-to-weight beyond piston aircraft across troop, gunship, and ambulance roles | `F-03` | P. Dorland & J. Nanney, *Dust Off* (`CMH Pub 90-28-1`, p. 68 — `SRC-604`) & `CMH Pub 90-4` (pp. 268–273 — `SRC-563`) |
| `1967` Central Highlands high-temperature (`95°F`) hover tests recorded `184 lb` (`UH-1D`) vs. `1,063 lb` (`UH-1H`) | `F-04` | P. Dorland & J. Nanney, *Dust Off* (`CMH Pub 90-28-1`, ch. 4 pp. 68–70 — `SRC-604`) |
| U.S. Army *Dust Off* crews transported `~850,000–900,000` patients (`1962–1973`), roughly half Vietnamese troops & civilians; Maj. Charles Kelly's `1 Jul 1964` Vĩnh Long radio reply (`"When I have your wounded."`) | `F-05` | P. Dorland & J. Nanney, *Dust Off* (`CMH Pub 90-28-1`, ch. 2 pp. 37–38, Epilogue pp. 116–117 — `SRC-604`) |
| Light `OH-6A Cayuse` ("Loach", `1966`) scout pairing and narrow tandem-seat `AH-1G Cobra` (`1967`); USMC twin-engine `AH-1J Sea Cobra` trials (`1971`) | `F-06` | `CMH Pub 90-4` (pp. 144–147, 265, 275–277 — `SRC-563`) & `Marines and Helicopters` (ch. 13 pp. 154–157 — `SRC-612`) |
| Heavy lift roles: `CH-47 Chinook`, `CH-46 Sea Knight` (`1967` structural cracks cutting USMC III MAF lift ~`47%`), open-frame `CH-54 Tarhe` ("Skycrane") & clinic pods, and `CH-53 Sea Stallion` aircraft recovery | `F-07` | `CMH Pub 90-4` (pp. 119, 269, 274 — `SRC-563`) & `Marines and Helicopters` (ch. 9–10 pp. 114–125, 189 — `SRC-612`) |
| USAF `HH-3E` / `HH-53` combat rescue, Maj. Harry Dunn's `17 Dec 1965` Cherry Point aerial refueling test (`Jun 1967` combat service), and mission reach limits | `F-08` | Maj. Earl H. Tilford, Jr., *Search and Rescue in Southeast Asia, 1961–1975* (`DTIC ADA114903`, pp. ii, 67, 82–84, 94–96, 155 — `SRC-613`) |
| RVNAF received large `UH-1` & `CH-47` fleets; nearly `6,000` manual pages remained untranslated by `May 1971`, post-`1973` parts shortages grounded fleets, ending in `Apr 1975` *Frequent Wind* ship deck evacuations | `F-09` | John T. Correll, *Vietnamization* (`SRC-603`), `Marines and Helicopters` (pp. 80–82 — `SRC-612`), USMC & USN `Apr 1975` records (`SRC-605`) |
| VPAF `919th Transport Regiment` (`1959`) operated Soviet-built `Mi-4` and `Mi-6 Hook` helicopters (`14 Mi-4` crews / `7 Mi-6` crews by early `1966`), carrying equipment, relocating `MiG` fighters (`Kiến An 1972`), and aiding `1971` Nhất Trai flood-dike repair | `F-10`, `F-11` | *Báo Nhân Dân* (`SRC-598/602`), *Thanh Niên* (`SRC-599`), *VietnamPlus/TTXVN* (`SRC-600`), *NXB Quân đội nhân dân* (`SRC-601`), cross-checked with `CIA / NPIC` declassified files (`SRC-594..597`) |
| Environmental physics & mechanical maintenance drove aircraft specialization across forces; complete VPAF war-wide flight totals & daily RVNAF rosters remain unestablished in accessible open sources | `I-01`, `U-01` | Cross-service synthesis (`SRC-612, 603, 604`) & archival gap disclosure (`SRC-597..602`) |

Dữ kiện F-n có nói trong lời đọc mà không vào bình luận: không có.

### Benchmark YouTube trực tiếp (`PM-15` — kiểm tra tìm kiếm `2026-12-14` & `2026-12-15`)

| Truy vấn / Video tiêu biểu | Kênh | Thời lượng / Dữ liệu ghi nhận | Nhận xét khác biệt (*Minimum Necessary Differentiation*) |
| :--- | :--- | :---: | :--- |
| *How Helicopters Changed The Vietnam War* | `Cinema Epoch` | Bản dài tổng hợp phim tư liệu | Dạng phim tài liệu cũ cắt nối quân sử Mỹ một chiều; không có phân tích thiết kế đa dạng lực lượng hai miền |
| *Helicopter Wars \| Vietnam Firefight!* | `DangerTV` | Hơn `1.4M` lượt xem | Giật gân tác chiến hỏa lực, thiếu bối cảnh khí hậu, thử nghiệm cao nguyên và hậu cần y tế / bảo trì |
| *OH-6 Hunter-Killer Teams* | `Black Rifle Coffee Company` | Hơn `2.5M` lượt xem | Phỏng vấn cựu binh tập trung riêng tổ đội tác chiến trinh sát Hoa Kỳ |
| *Piasecki H-21* (`0BG3GI1_a80`) | `Dark Skies` | `9:36` · `300,515` lượt xem | Chuyên sâu từng chiếc đơn lẻ, không đặt trong bức tranh tiến hóa toàn cảnh nhiều lực lượng |
| *The Vietnam War: Helicopters* (`kwRhYTYppTQ`) | `PA Veterans Museum` | `3:28` · `106,765` lượt xem | Clip bảo tàng ngắn; chưa nối từ `H-21`, `CH-54`, *Dust Off* sang `VNAF` & `919th Regiment` miền Bắc |

- **Kết luận định vị (`Search + Browse`):** Người xem tìm *Vietnam War helicopters* thường gặp các video nặng hỏa lực Mỹ hoặc chỉ xoay quanh *Huey*. **`The Helicopters of the Vietnam War Explained`** (`44` ký tự, `< 60` ký tự chuẩn desktop/mobile, bám sát `HG-1` `Title B`) mở thẳng câu hỏi hình dáng từ chiếc `H-21` uốn cong đến `CH-54` không khoang, giải thích bằng thử nghiệm cao nguyên & giới hạn bảo dưỡng, đồng thời đặt song hành góc nhìn `RVNAF` và Trung đoàn `919` (`Mi-4`/`Mi-6`) miền Bắc.

---

## 1. YouTube Long-form (`YouTube Studio > Create > Upload videos`)

### 1.1. Title (Tiêu đề — `< 60` ký tự chuẩn di động/desktop, copy-paste)

- **Phương án 1 (Ưu tiên — Bám `PACKAGING-LOCKED`, ghép Thumbnail 1 `BEYOND THE HUEY`, `44` ký tự):**
```text
The Helicopters of the Vietnam War Explained
```

- **Phương án 2 (Thử A/B *Test & Compare* — Điểm móc hình dáng lạ, ghép Thumbnail 2 `WHERE'S THE CABIN?`, `47` ký tự):**
```text
Why Vietnam War Helicopters Looked So Different
```

- **Phương án 3 (Thử A/B *Test & Compare* — Tương phản hai miền, ghép Thumbnail 3 `TWO SIDES`, `42` ký tự):**
```text
Vietnam War Helicopters: From Huey to Mi-6
```

**Chiến lược test:** Giữ `Title 1` (`HG-1` locked) cho cả 3 thumbnail ở vòng đầu để cô lập hiệu ứng hình ảnh (`Test & Compare` đánh giá theo watch time, chỉ bật sau khi chuyển khỏi `Private`). Nếu Owner duyệt mở thử title, chạy vòng riêng hoặc ghi rõ không quy riêng hiệu quả cho ảnh.

### 1.2. Video Description (Copy-Paste Ready — YouTube Studio)

```text
Image: Genuine archival US Army/USMC/USAF film & photos (PD-USGov, NARA CC0 1.0, CC BY 3.0, KOGL Type 1) alongside verified museum specimens (CC0, CC BY-SA 2.0, CC BY 2.0) and original borderless editorial maps/graphics. Thumbnails are editorial illustrations based on historical aircraft references, not archival photographs.
Script: Original documentary synthesis grounded in U.S. military histories, declassified aerial intelligence, and Vietnamese historical accounts.
Narration: Natural AI-assisted English narration (Chuck Miller voice profile) with curated editorial score and subtle sound cues; archival film audio tracks muted.
Note: Non-operational historical and aviation design documentary — no combat tactics, weapons aiming, or flying instruction.

A flying banana, a helicopter that looks like it's missing half its body, and the famous Huey. Why did the Vietnam War need so many different helicopters?

Explore the aircraft that shaped the war across North and South Vietnam — from the H-21 Flying Banana and UH-1 Huey to the Chinook, Skycrane, and Soviet-built Mi-4 and Mi-6. Discover how heat, engineering, maintenance and rescue missions shaped these very different machines, and see what the historical record tells us about keeping them flying.

CHAPTERS
0:00 A Sky Full of Unusual Shapes
0:20 The Flying Banana & the Choctaw
1:23 The Huey: Same Shape, Different Performance
2:31 The Loach & the Cobra
3:24 The Heavy Lifters: Chinook to Skycrane
4:52 Dust Off & Rescue
5:51 Keeping Helicopters Flying: North & South
6:53 The Final Days & Legacy

VERIFIED HISTORICAL ARCHIVES & RESEARCH NOTES
Complete claim-to-source ledger, limitations, and museum attributions live in our accompanying Episode Research Notes dossier.

Primary & Secondary References:
• U.S. Army CMH Pub 90-4 — Vietnam Studies: Airmobility, 1961–1971 (Lt. Gen. John J. Tolson): https://archive.org/details/airmobility1961100tols
• HQ USMC History — Marines and Helicopters, 1962–1973 (LtCol. William R. Fails): https://archive.org/details/MarinesAndHelicopters1962-1973
• U.S. Army CMH Pub 90-28-1 — Dust Off: Army Aeromedical Evacuation (Peter Dorland & James Nanney): https://archive.org/details/CMHPub90-28
• Office of Air Force History — Search and Rescue in Southeast Asia, 1961–1975 (Maj. Earl H. Tilford, Jr.): https://archive.org/details/DTIC_ADA114903
• Declassified CIA / National Photographic Interpretation Center (NPIC) Records (1967–1969)
• Vietnamization Analysis — Air & Space Forces Magazine (John T. Correll): https://www.airandspaceforces.com/article/vietnamization/
• Vietnamese Accounts — Bao Nhan Dan, Thanh Nien, VietnamPlus (TTXVN), and History of the 916th Regiment (NXB QDND, 2015)

VISUAL ARCHIVES & ATTRIBUTION CREDITS
• US National Archives (NARA) 127-R-4819 (1967, CC BY 3.0); ARC 654153 (1963, CC0 1.0); LC-47746a (1964, PD-USGov); USAF-38641 (1964, PD-USGov); ARC 31818 / 111-LC-52590 (1968, PD-USGov); U.S. Army DASPO 1040VI1524 (PD-USGov); DoD / 101st Airborne (1968, PD-USGov); U.S. Army 159th Aviation UH-1H specimen (1990, PD-USGov).
• KTV / National Archives of Korea — Fierce Tiger Division archival footage (1967, KOGL Type 1).
• Museum & archival photographers: Balon Greyjoy (UH-1, CC0), Alan Wilson (Skycrane, CC BY-SA 2.0), USMC Archives (Sea Stallion, CC BY 2.0), Eric Friedebach (HH-3E, CC BY 2.0), and kitmasterbloke (Mi-4 #5951 & Mi-6 #7609 at Hanoi Air Defense–Air Force Museum, CC BY 2.0).

ABOUT WHERE THEY STOOD
Historical storytelling grounded in documented archives from multiple perspectives — exploring the machines, evidence gaps, and human decisions behind historical events.

#VietnamWar #MilitaryHistory #AviationHistory #HelicopterHistory #HistoryDocumentary
```

### 1.3. Thumbnails (`1920×1080`, YouTube Studio *Test & Compare* — Editorial Illustration `T8`)

| Biến thể | Tệp tải lên (`1920×1080`, `< 620 KiB`, gốc minh họa AI từ tư liệu thật) | Điểm nhấn, Độ chính xác kỹ thuật & Vùng an toàn (`7:37`) |
| :--- | :--- | :--- |
| **A — Fleet Shapes / Control *(Ưu tiên mặc định)*** | [`thumbnail_1_fleet-shapes.jpg`](thumbnail_1_fleet-shapes.jpg) / [`thumbnail_16x9.jpg`](thumbnail_16x9.jpg) (`611.3 KiB`) | Tranh minh họa biên tập đối chiếu `H-21` (*Flying Banana*), `UH-1` (`709` cửa trượt mở), và `CH-54` (*buồng lái kính trước nguyên vẹn + lưng rỗng*); chữ **`BEYOND THE HUEY`** nổi bật góc trên trái, góc dưới phải thoáng sạch cho mốc `7:37`. |
| **B — Visual Mystery / Challenger** | [`thumbnail_2_skycrane-no-cabin.jpg`](thumbnail_2_skycrane-no-cabin.jpg) (`569.5 KiB`) | Đã sửa triệt để lỗi mất buồng lái của bản nháp trước: **`CH-54 Tarhe` có đủ cabin kính phi công ở mũi** + thân sau rỗng bụng cẩu lựu pháo `105mm` giữa trời; chữ **`WHERE'S THE CABIN?`**, sạch 100% góc dưới phải. |
| **C — Multi-force / Challenger** | [`thumbnail_3_two-skies-chinook-mi6.jpg`](thumbnail_3_two-skies-chinook-mi6.jpg) (`552.1 KiB`) | Tách chéo sạch không khói nổ: **`CH-47 Chinook`** trên thung lũng xanh (trái) đối diện **VPAF `Mil Mi-6 Hook #7609`** xanh ô-liu mang phù hiệu sao vàng nền đỏ trên nền trời chiều (phải); chữ **`TWO SIDES`**. |

*(Ghi chú minh bạch: Cả 3 ảnh là minh họa biên tập `T8` dựng từ tham chiếu `VA-05/14/17/24/25/29/31/32` theo chỉ đạo trực tiếp của Owner ngày `2026-12-16`, không phải ảnh chụp lịch sử thô; được công bố minh bạch trong phần Mô tả video §1.2 và không tuyên bố `0 C2PA`.)*

### 1.4. YouTube Studio Tags (`433/500` ký tự — Copy-Paste)

```text
Where They Stood, Vietnam War helicopters, helicopters of the Vietnam War, Vietnam War documentary, military aviation history, H-21 Flying Banana, UH-34 Choctaw, UH-1 Huey turbine, OH-6A Cayuse Loach, AH-1G Cobra, CH47 Chinook Vietnam, CH46 Sea Knight, CH54 Skycrane, CH53 Sea Stallion, Dust Off Vietnam, Major Charles Kelly, HH-3E Jolly Green Giant, VNAF helicopters, VPAF 919th Regiment, Mil Mi-4 Mi-6 Hook, Operation Frequent Wind
```

### 1.5. YouTube Studio Settings (`Channel/Platform-Settings.md`)
- **Visibility first upload:** Upload **Private** -> chờ kiểm `Checks (Copyright / Restrictions)` xong (`PM-13`) -> kiểm trên điện thoại & PC (bật/tắt track phụ đề `English`, kiểm độ sáng nền video/chữ, âm lượng lời thoại & khoảng lặng Kelly `S35`) -> chỉ chuyển **Public** khi sạch `0` khiếu nại Content ID.
- **Made for kids:** `No, it's not made for kids`.
- **Altered or synthetic content:** **`Yes`** *(lựa chọn thận trọng theo `Channel/Platform-Settings.md`, `D-031`, `D-033`: giọng đọc AI-assisted `Chuck Miller`, đồ họa bản đồ & minh họa biên tập nền không phải phim tư liệu thô)*.
- **Paid promotion:** Unticked (`No`).
- **Category / Language:** `Education` (hoặc `Documentary` nếu bật) / Video language: `English (United States)`.
- **Subtitles:** Đã nhúng sẵn soft track UTF-8 `subrip eng default=1 forced=0` trong tệp `.mkv`; vẫn nên tải bổ sung tệp rời `.srt` UTF-8 trong YouTube Studio Subtitles editor và kiểm lại cue sau khi xử lý.
- **Native End Screen (`7:28–7:37` / `448.33–457.33 s` — `9.00 s` thực tế từ `timeline.json`):** Khớp cửa sổ `5–20 s` của YouTube (`SC-S49` dài trọn `9.00 s` tách riêng khỏi `SC-S48` *Selected Sources*). Thêm `2` thành phần bên vùng phải tối đã chừa trống (`x = 1160..1860`): **1 video element** (*The Weapons of the Vietnam War Explained* — EP-01 hoặc *Best for viewer*) + **1 Subscribe badge** bên dưới/góc phải.

### 1.6. Pinned Comment (Copy-Paste Ready — `D-053` sạch mã nội bộ)

```text
A flying banana, a Skycrane that looks like it's missing half its fuselage, and the enormous Soviet-built Mi-6. Which helicopter silhouette surprised you most? And notice around 5:01 when Maj. Kelly's radio call hits — sitting with only the aircraft ambient hush says more than music ever could.

Historical notes & records: U.S. Army operational, medical, and highland hover-test accounts come from Lt. Gen. John J. Tolson's Vietnam Studies: Airmobility (CMH Pub 90-4) and Peter Dorland & James Nanney's Dust Off (CMH Pub 90-28-1). Marine Sea Knight, UH-34 Choctaw, and Sea Cobra history draws from LtCol. William R. Fails's Marines and Helicopters, 1962–1973, and Air Force aerial-refueling rescue accounts come from Maj. Earl H. Tilford's Search and Rescue in Southeast Asia, 1961–1975. South Vietnamese manual translation bottlenecks follow John T. Correll's Vietnamization analysis, while North Vietnam's 919th Transport Regiment records combine official accounts from Bao Nhan Dan, Thanh Nien, VietnamPlus (TTXVN), and NXB Quan doi nhan dan (2015) cross-checked against declassified CIA/NPIC aerial intelligence reports. What remains open in public records: complete war-wide VPAF helicopter sortie totals and day-by-day post-1973 VNAF fleet grounding rosters. All archive links live in the description above.
```

---

## 2. YouTube Release Checks & `🔴 HG-3` Sign-off (`2026-12-16`)

- **Chapters (`https://support.google.com/youtube/answer/9884579`):** Đã gộp `Selected Sources` (`7.50 s`) và `Credits` (`9.00 s`) vào chương cuối `6:53` (`44.75 s`) để **8/8 chapters** đều `>= 20 s` (trên ngưỡng `10 s` của YouTube) và khớp đúng `timeline.json` `v1.3`.
- **End screens (`https://support.google.com/youtube/answer/6388789`):** `SC-S49` (`448.33–457.33 s`) đạt **`9.00 s`** (nằm gọn trong cửa sổ `5–20 s`).
- **A/B Test & Compare (`https://support.google.com/youtube/answer/16391400`):** Tối đa `3` biến thể, đánh giá theo watch time, chỉ bật sau khi thoát `Private`.
- **Subtitles (`https://support.google.com/youtube/answer/2734698`):** Hỗ trợ `.srt` UTF-8.
- **Cổng cứng `🔴 HG-3`:** Mở cho Owner kiểm bản `.mp4`/`.mkv`, phụ đề `.srt`, quyền/attribution và phê duyệt trước khi chuyển `Public`.
