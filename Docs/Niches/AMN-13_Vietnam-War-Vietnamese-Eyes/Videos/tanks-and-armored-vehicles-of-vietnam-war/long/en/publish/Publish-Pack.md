# Gói Xuất bản Video (Publishing Package — Long 16:9)

| Trường | Giá trị |
| :--- | :--- |
| **Video** | `AMN-13`, `EP-06` Long — *The Tanks and Armored Vehicles of the Vietnam War* ([`05_SCRIPT.md`](../05_SCRIPT.md) `v1.0`) |
| **Kịch bản & Nguồn gốc** | [`05_SCRIPT.md`](../05_SCRIPT.md) (`v1.0`) · [`02_SOURCE_DOSSIER.md`](../../../02_SOURCE_DOSSIER.md) (`v1.1`) · [`08_FINAL_QC.md`](../08_FINAL_QC.md) (`🟡 Chờ Owner kiểm HG-3`) |
| **Quy chuẩn áp dụng** | [`Platform-Settings.md`](../../../../../Channel/Platform-Settings.md) (`CH-5`), [`Editorial-and-Trust.md`](../../../../../Channel/Editorial-and-Trust.md) (`CH-9`, `CH-10`), `D-012 / D-033 / D-038 / D-046 / D-133 / D-185` |
| Trạng thái đăng | Chưa đăng — Đã dựng `--quality final` `VP-042_en` (`sha256_12: 08b76728eb8c`, `468.50 s`), chờ Owner kiểm điện thoại / PC ở 🔴 HG-3 rồi tải Private |
| **Bước tiếp theo** | Owner kiểm bản dựng `.mkv` (`16:9`, bật/tắt phụ đề `.srt`) trên điện thoại/PC & xem 3 biến thể thumbnail tại `🔴 HG-3` ([`08_FINAL_QC.md`](../08_FINAL_QC.md)), sau đó tải **Private** lên YouTube (§1), kiểm quét `Content ID` rồi mới chuyển **Public** và ghi link + số phút (`KPI-7`) vào [`Results.md`](../../../Results.md). |

---

## At a glance — Tệp tải lên & Kiểm chứng kỹ thuật (`VP-042_en`)

| Hạng mục | Tệp khóa (`08b76728eb8c`) | Thông số đo thực tế (`08_FINAL_QC.md`) |
| :--- | :--- | :--- |
| **Video chuẩn (`.mkv`, ưu tiên tải YouTube `D-185`)** | [`VP-042_en`](../../../produce/VP-042_en/project.json) $\rightarrow$ `produce/VP-042_en/build/tanks-and-armored-vehicles-of-vietnam-war.mkv` | `1920×1080` (`16:9`), `30 fps`, `468.50 s` (`07:48`), `109.77 MiB` (`115,098,791 bytes`), `sha256_12: 08b76728eb8c`, `c2pa = 0`, `-14.5 LUFS / -1.0 dBTP` |
| **Phụ đề mềm tích hợp + tệp `.srt` rời (`D-185`)** | `produce/VP-042_en/build/tanks-and-armored-vehicles-of-vietnam-war.srt` | Soft track `subrip eng default=1 forced=0`, `185/185` cues (`915ef2e49888`), `0` phụ đề đốt cứng trên ảnh video |
| **3 biến thể Thumbnail `16:9` (*Test & Compare*, `1920×1080`)** | [`thumbnail_1_fleet-armor.jpg`](thumbnail_1_fleet-armor.jpg) (ưu tiên -> [`thumbnail_16x9.jpg`](thumbnail_16x9.jpg)), [`thumbnail_2_six-gun-ontos.jpg`](thumbnail_2_six-gun-ontos.jpg), [`thumbnail_3_mud-and-steel.jpg`](thumbnail_3_mud-and-steel.jpg) | Bản sao đồng bộ tại [`photo-set/`](../../../photo-set/); nền ảnh lịch sử (`PD-USGov` / `CC BY-SA 4.0`), góc dưới phải thoáng sạch cho nhãn `7:48` |
| **Nền tảng mục tiêu (`D-012`, `D-046`)** | **YouTube Long-form (`Where They Stood`)** | Bản dài `16:9` trên kênh chính thức; liên kết phễu từ Short `VP-041_en` |
| **Biến đổi cần ghi nhận (`PM-9`)** | Tập #06 (*EP-06*) Trụ cột `01 · Military Encyclopedia` | Natural Runtime `468.50 s` (`7:48`), `70/70` take `Chuck Miller · eleven_v4`, `3` bản đồ Natural Earth 3 stage (`S11/S25/S29`), `10` clip lưu trữ `DAR 4:3/16:9` + ảnh toàn cảnh chống double-crop `MO-13` |

---

## 0. Bảng đối chiếu nội bộ cho bình luận nguồn & Benchmark thị trường (`D-053`, `PM-12`, `PM-15` — KHÔNG copy-paste khối này để đăng)

*Lưu ý (`D-053` / `PM-12`): Đoạn 2 của bình luận ghim bên dưới (`§1.6`) chỉ dùng tên đầy đủ của sử liệu, báo cáo giải mật và bảo tàng công khai — tuyệt đối **không** chứa mã `F-n`, `SRC-n`, `VA-n`, `VF-n` hay URL; đường dẫn chi tiết nằm trong Mô tả YouTube (`§1.2`) và [`Episode-Research-Notes.md`](Episode-Research-Notes.md).*

| Tuyên bố trong bình luận ghim & video | `F-n` / `I-n` / `U-n` kịch bản | Nguồn đối chứng & mã nội bộ (`SRC-n`) |
| :--- | :---: | :--- |
| Pre-1965 U.S. terrain doubts and the 1967 MACOV survey (`61%` dry / `46%` wet with organic support) | `F-01`, `F-02` | Gen. Donn A. Starry, *Mounted Combat in Vietnam* (`CMH Pub 90-17-1`, pp. 9–10, 52 — `SRC-562`) |
| `M113` at Ap Bac (`1963`: `>= 14` gunners killed), `46` ARVN field shields (`ACAV`), and `>90%` ARVN mechanical readiness (`1963–1965`); `M114` dropped by ARVN (`1964`) vs. U.S. Army (`1973`) | `F-03`, `F-04`, `F-05`, `F-06`, `I-03`, `U-01` | *Mounted Combat in Vietnam* (pp. 38 & ch. II — `SRC-562`) |
| ARVN `M41A3` squadrons (`1965`) & PAVN training `M41-A1`; Marine `M48` landing at Da Nang (`1965`) & ARVN 20th Armor `1971` conversion (`adding machine` term gap) | `F-07`, `F-08`, `U-01` | *Mounted Combat in Vietnam* (`SRC-562`), *1965 Buildup* (`SRC-621`), *Nhan Dan Special* (`SRC-625`) |
| `M50 Ontos` anti-tank battalions shrank to companies (`late 1967`) & cleared Hue streets (`Feb 1968`); `LVTP-5` (`45 short tons`) rooftop riding recalled by Brig. Gen. William Weise; `M551 Sheridan` `$300k` criticism & `15 Feb 1969` combustible-case blast | `F-09`, `F-10`, `F-11`, `F-12`, `I-04` | HQ USMC *1968 Defining Year* (`pp. 187, 190, 202, 296n` — `SRC-620`), *1965 Buildup* (`SRC-621`), *Mounted Combat* (`SRC-562`) |
| PAVN Regiment `202` founded `Oct 1959`; Battalion `198` `PT-76` crossing Se Pon on Van Kieu rafts (`CIA NPIC L-4878`), Ben Het (`Mar 1969` sole clash with U.S. tanks), Laos march (`10/11 PT-76` `1969–70`), Quang Tri `1972` (`~36-ton T-54/55` vs `ARVN M48`), `BTR-50/K-63` Ben Hai (`Apr 1972`), and `1975` (`#390, #843, R15`) | `F-13`, `F-14`, `F-15`, `F-16`, `F-17`, `F-18`, `F-19`, `F-20`, `I-01`, `I-02` | *Nhan Dan* (`SRC-623/625/627`), *BTLSQG* (`SRC-578/626`), *Thanh Nien* (`SRC-628/629`), `CIA NPIC L-4878` (`SRC-622`), *Mounted Combat* (`SRC-562`) |
| U.S. supply chain fulfilling `50–60%` spare demands, Saigon scrounging, and `26` acres of uncataloged containers in Okinawa | `F-21`, `I-03` | *Mounted Combat in Vietnam* (`SRC-562`, Okinawa container audit notes) |

Dữ kiện F-n có nói trong lời đọc mà không vào bình luận: không có.

### Benchmark YouTube trực tiếp (`PM-15`, đo `youtube_search.py` `2026-12-16`, `hl=en&gl=US`)

| Truy vấn / Video tiêu biểu (`tanks of the vietnam war` / `armored vehicles vietnam war`) | Kênh | Thời lượng | Lượt xem | Nhận xét khác biệt (*Minimum Necessary Differentiation*) |
| :--- | :--- | :---: | ---: | :--- |
| *US Tanks & Armour in the Vietnam War* (`R4DW0Ixbwr0`) | `The Tank Museum` | `17:03` | `364,018` | Giảng thuyết bảo tàng rất uy tín nhưng tập trung **chỉ xe Mỹ** (`US Tanks & Armour`), chưa kể nhánh ARVN/QĐNDVN & hậu cần song hành |
| *How Did American Tanks Fair In Vietnam \| Greatest Tank Battles* (`b1deo0mda1I`) | `Timeline` | `48:15` | `3,771,394` | Phim tài liệu truyền hình `48m` thiên về trận đánh lớn của Mỹ |
| *How Effective Were American Tanks In The Vietnam War?* (`QcjTWVL8X9Q`) | `War Stories` | `47:57` | `1,937,507` | Series dài `48m`, chủ yếu tường thuật hiệu quả chiến đấu xe Mỹ |
| *Why Life For USA Tank Crews in Vietnam SUCKED* (`2jK5EV2_cMk`) | `The Infographics Show` | `17:31` | `307,543` | Hoạt hình 2D giật gân tập trung riêng kíp tăng Mỹ |
| *Every U.S. Vehicle Used in Vietnam War* (`Sfihxox1JHI`) | `Statewide USA` | `12:32` | `78,716` | Dạng danh mục liệt kê một phía, thiếu chuyện con người & đối chứng 3 lực lượng |
| *The Forgotten Main Battle Tank Duel at Đông Hà* (`X2W6VMWbMUg`) | `Memory of South Vietnam` | `11:22` | `25,932` | Tách riêng trận Đông Hà, không bao quát toàn bức tranh thiết giáp hai miền |

- **Kết luận định vị (`Search + Browse`):** Thị trường Search chủ yếu là phim truyền hình `48` phút hoặc danh mục riêng xe Mỹ (*The Tank Museum*, *Statewide USA*). **`The Tanks and Armored Vehicles of the Vietnam War`** (`49` ký tự, `< 60` ký tự chuẩn desktop/mobile, bám `HG-1` `PACKAGING-LOCKED`) đáp ứng trọn vẹn ý định tìm kiếm đa lực lượng (`U.S.`, `ARVN`, `QĐNDVN`), mở bằng chiếc `Ontos` 6 nòng gây tò mò và kết bằng hậu cần con người gọn súc tích trong `7:48`.

---

## 1. YouTube Long-form (`YouTube Studio > Create > Upload videos`)

### 1.1. Title (Tiêu đề — `< 60` ký tự chuẩn di động/desktop, copy-paste)

- **Phương án 1 (Ưu tiên — Bám `PACKAGING-LOCKED`, ghép Thumbnail 1 `VIETNAM WAR ARMOR`, `49` ký tự):**
```text
The Tanks and Armored Vehicles of the Vietnam War
```

- **Phương án 2 (Thử A/B *Test & Compare* — Khí chất tập phim, ghép Thumbnail 2 `SIX GUNS. NO TURRET.`, `48` ký tự):**
```text
Vietnam War Armor: The Strange Stories Behind It
```

- **Phương án 3 (Thử A/B *Test & Compare* — Đối chiếu địa hình & học thuyết, ghép Thumbnail 3 `DIFFERENT STEEL. SAME MUD.`, `46` ký tự):**
```text
Why Planners Thought Tanks Would Fail in Vietnam
```

### 1.2. Video Description (Copy-Paste Ready — YouTube Studio)

```text
Image: Archival U.S. Army, USMC, NARA & CIA/NPIC photography and motion film (Public Domain, CC BY 2.0) paired with creative-commons museum specimens (CC BY-SA 4.0 / CC BY 3.0 / CC BY 2.5 / CC BY-SA 3.0) and Natural Earth base orientation maps.
Script: Independent documentary synthesis grounded in U.S. Army & Marine Corps official histories, declassified aerial intelligence, and Vietnamese historical & museum records.
Narration: Natural AI-assisted English narration (Chuck Miller voice profile) with original editorial score; archival film audio tracks muted.
Note: Non-operational armored design and logistics documentary—no tactical combat tutorials, armor penetration tables, or technical maintenance/demolition instructions.

Before 1965, American armor schools barely taught Vietnam. Planners feared flooded rice paddies and monsoon mud would stop heavy steel cold. Yet American, South Vietnamese, and North Vietnamese forces all committed radically different machines—from the six-barreled M50 Ontos and rooftop-ridden LVTP-5s to field-shielded M113 ACAVs, amphibious PT-76s, and T-54/T-55s.

Drawing on military histories from all three sides, field mechanic records, and surviving museum relics, this episode traces why planning assumptions collided with real mud, and how ordinary crews and mechanics kept these machines running.

CHAPTERS
0:00 A Six-Gun Curiosity & Multi-Force Armor
0:33 Paper vs. Mud: 1967 Terrain Survey & Pattons
1:36 North Vietnam's First Tank Regiment (1959)
1:53 Ap Bac, M113 ACAV Shields & Field Mechanics
2:40 Laos Logistics & M114 Paperwork Delay
3:24 Ontos at Hue, LVTP-5 Rooftops & Sheridan
4:41 Lang Vei, Ben Het, Ben Hai & Quang Tri (1968-1975)
6:38 26 Acres in Okinawa & The People Behind Steel
7:23 Selected Sources
7:34 Credits & Related Episode

VERIFIED HISTORICAL ARCHIVES & RESEARCH NOTES
Complete claim-to-source ledger, evidence limits, and full museum attributions live in our accompanying Episode Research Notes dossier.

Primary & Secondary References:
• U.S. Army CMH Pub 90-17-1 — Vietnam Studies: Mounted Combat in Vietnam (Gen. Donn A. Starry): https://archive.org/details/DTIC_ADA093888
• HQ USMC History — U.S. Marines in Vietnam: The Defining Year, 1968 (Jack Shulimson et al.): https://archive.org/details/USMarinesInVietnamTheDefiningYear1968
• HQ USMC History — The Landing and the Buildup, 1965 (Jack Shulimson & Maj. Charles M. Johnson): https://archive.org/details/TheLandingAndTheBuildup
• Declassified CIA / NPIC Briefing Board L-4878 — PT-76 Amphibious Tanks, Lang Vei (26 Feb 1968): https://archive.org/details/cia-readingroom-document-cia-rdp79-00849a001200030005-3
• National Museum of Vietnamese History — Quang Tri 1972 & National Treasure T-54B #843 / T-59 #390: https://baotanglichsu.vn/vi/Articles/1508/51535/bao-vat-quoc-gia-trong-bao-tang-luc-luong-tang-thiet-giap.html
• Nhan Dan — Armored Corps 65th Anniversary & Van Kieu Se Pon Accounts: https://special.nhandan.vn/binh-chung-tang-thiet-giap-tang-them-suc-manh-dot-kich-cua-QDNDVN/index.html
• Thanh Nien — PT-76 Laos March / Ben Het (1969) & BTR-50PK / K-63 Crossing Limits (1972): https://thanhnien.vn/xe-boc-thep-k-63-vuot-hao-di-duong-nghieng-trung-quoc-giup-viet-nam-185261113213209844.htm

VISUAL ARCHIVES & ATTRIBUTION CREDITS
• Film Archives (PD-USGov / CC0): NARA / DoD ARC 28715 (1962 Demos); NARA / Signal Corps 111-TF-4137 (1960s Training); NARA / DASPO 1040VI0787 (Feb 1967); DoD PIN 27007 (1966) & PIN 30249 (1969); NARA 111-LC-50920 (Nov 1966).
• Archival & Museum Photographers: USMC Archives (COLL/4932 & COLL/5791, CC BY 2.0); J. Schierbecker (M50 Ontos, CC BY-SA 4.0); Z3144228 (T-54 Hanoi Museum, CC BY-SA 4.0); Nick-D (PT-76, CC BY-SA 4.0); Bukvoed (BTR-50PK Latrun, CC BY 2.5); HappyMidnight (T-54 #848 HCMC Museum, CC BY-SA 3.0); Max Smith (Type 63 Beijing, PD); NARA / U.S. Army & Marine Corps collections (PD).
Map data: Natural Earth (illustrative orientation only).

ABOUT WHERE THEY STOOD
Historical storytelling grounded in documented archives from every angle — exploring the machines, evidence gaps, and human decisions behind historical events.

#VietnamWar #MilitaryHistory #VietnamWarTanks #ArmoredVehicles #HistoryDocumentary #WhereTheyStood
```

### 1.3. Thumbnails (`1920×1080`, YouTube Studio *Test & Compare*)

| Biến thể | Tệp tải lên (`1920×1080`, `0` C2PA) | Điểm nhấn & An toàn nhãn thời lượng (`7:48`) |
| :--- | :--- | :--- |
| **A — Fleet Shapes *(Ưu tiên mặc định)*** | [`thumbnail_1_fleet-armor.jpg`](thumbnail_1_fleet-armor.jpg) / [`thumbnail_16x9.jpg`](thumbnail_16x9.jpg) | Chia khối không đối xứng kiểu `EP-03`: `VA-10` màu 6 nòng `M50 Ontos` (trái) + `VA-23` `M48A3` rửa bùn đỏ (trên phải) + `VA-15` `T-54` bảo tàng Hà Nội (dưới phải); chữ **`VIETNAM WAR ARMOR`** ở đáy trái, góc dưới phải tối thoáng cho mốc `7:48`. |
| **B — Odd Silhouette *(Thử tò mò)*** | [`thumbnail_2_six-gun-ontos.jpg`](thumbnail_2_six-gun-ontos.jpg) | Toàn khung `VA-12` (`4368×2912`, giữ trọn `6` nòng `106mm` bên phải), mảng scrim tối trái + chữ **`SIX GUNS. / NO TURRET.`** + phụ đề 2 dòng dễ đọc trên điện thoại. |
| **C — Two Sides / Terrain *(Thử đối xứng)*** | [`thumbnail_3_mud-and-steel.jpg`](thumbnail_3_mud-and-steel.jpg) | Chia đôi đối xứng: `M48A3 Patton` (trái) cạnh `PT-76` lội nước (phải); dải tối trên + chữ **`DIFFERENT STEEL. SAME MUD.`**, chừa sạch 100% góc dưới phải. |

### 1.4. YouTube Studio Tags (Copy-Paste)

```text
Where They Stood, Vietnam War tanks, armored vehicles Vietnam War, Vietnam War documentary, M50 Ontos Hue, M48 Patton Vietnam, M113 ACAV Vietnam, M551 Sheridan Vietnam, LVTP-5 Vietnam, PT-76 Lang Vei, Battle of Ben Het tanks, T-54 Quang Tri 1972, BTR-50PK K-63 Vietnam, PAVN 202nd Armored Regiment, ARVN M41 Walker Bulldog, military history documentary
```

### 1.5. YouTube Studio Settings (`Channel/Platform-Settings.md`)
- **Visibility first upload:** Upload **Private** $\rightarrow$ chờ kiểm xong `Checks (Copyright / Restrictions)` (`PM-13`) $\rightarrow$ kiểm trên điện thoại & PC (bật/tắt phụ đề `English`, độ đọc `Selected Sources`, âm lượng `NO-HUMOR ZONE`) $\rightarrow$ chỉ chuyển **Public** khi `0` khiếu nại Content ID.
- **Made for kids:** `No, it's not made for kids`.
- **Altered or synthetic content:** **No** theo `Platform-Settings.md` (`CH-5` — `0` ảnh AI giả lập tư liệu; 100% phim/ảnh lịch sử thật + bản đồ đồ họa phẳng; giọng đọc AI ghi minh bạch trong Mô tả & Research Notes).
- **Paid promotion:** Unticked (`No`).
- **Category / Language:** `Education` · Video language: `English` · Title & description language: `English` · `This content has never aired on television in the U.S.`.
- **Subtitles:** Đã nhúng sẵn soft track `subrip eng default=1 forced=0` trong `.mkv`; tải kèm `tanks-and-armored-vehicles-of-vietnam-war.srt` qua *With timing* để đồng bộ trình sửa phụ đề Studio.
- **Native End Screen (`7:34–7:48.5` / `453.5–468.5 s` — `15.0 s`):** Đặt bên 2/3 phải sạch (`x > 640`): **1 video element** (*The Weapons of the Vietnam War Explained* — EP-01) + **1 Subscribe badge**.

### 1.6. Pinned Comment (Copy-Paste Ready — `D-053` sạch mã nội bộ)

```text
Which detail in this story caught you off guard—seeing U.S. Marines riding on top of a 45-ton LVTP-5 roof, North Vietnam's Van Kieu villagers hauling PT-76 shells on bamboo rafts across the Se Pon, or postwar auditors opening 26 acres of spare-parts containers in Okinawa with no inventory catalog? And around 5:12 on Ben Het, it helps to separate the one tank clash involving U.S. tanks from the much larger armored battles fought across Quang Tri in 1972.

Historical notes & records: U.S. Army operations, MACOV terrain ratings, Ap Bac M113 shields, ARVN maintenance rates, M114 timelines, Sheridan procurement/combat blasts, Ben Het, and Okinawa spare inventories draw from Gen. Donn A. Starry's Mounted Combat in Vietnam (U.S. Army CMH Pub 90-17-1). U.S. Marine Corps M50 Ontos, Hue street support, and LVTP-5 accounts come from Jack Shulimson et al., U.S. Marines in Vietnam (1965 & 1968 volumes, HQ USMC). North Vietnamese Regiment 202 founding, PT-76 Laos march, Ben Het, Ben Hai river groundings (K-63/BTR-50PK), Quang Tri 1972, and Independence Palace vehicles combine official accounts from the National Museum of Vietnamese History, Nhan Dan, and Thanh Nien interviews with Maj. Gen. Le Xuan Kien and Col. Nguyen Khac Nguyet, cross-checked against declassified CIA/NPIC briefing board L-4878 (26 Feb 1968). What remains open in public records: primary South Vietnamese Armor Corps archives independent of U.S. advisory records, and complete daily mechanical attrition rosters across all sides from 1965 to 1975. All archive links sit in the description above.
```
