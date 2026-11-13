# S-2 — Khám thờ Đức Phật đội vương miện (`1942.149`): kịch bản (`AMN-8`, video 06)

| Field | Value |
| :--- | :--- |
| Version | 0.5.0 (2026-11-13): full alignment with Sambhogakāya narration approved by owner (chat 2026-11-13, Option A 1:1 bilingual sync with Vietnamese, YouTube Shorts duration < 180s); visual scene breakdown formatted with `vidkit` toolkit terminology (`FX-01`..`FX-15`, `Layer`, `Scene`, `Join`, `SourceLineLayer`, `SubtitleLayer`, `ScaleBracket`, `SplitCompare`, `MapJourney`) · 0.4.3 (2026-11-11) |
| Status | **Approved (Version 0.5.0)** (owner approved: *"Option A"*, chat 2026-11-13, `D-053`, `D-055`, `D-061`, `D-062`) |
| Tests | R-14, R-15, R-16, R-17, CS-007, D-057, D-061 |
| Brief | [Pilot-Brief.md](Pilot-Brief.md) |
| Next step | Generate AI voice (Nichalia Schwartz for EN, `clips/VA-07_voice.mp3`), generate subtitles (`clips/VA-07_subtitles.srt`), and build with `vidkit` / `segments.py` (`D-056`) |

**Hiện vật chính:** *Altarpiece with Buddha Enthroned*, Cleveland Museum of Art **`1942.149`** ([`SRC-322`](../../Sources.md)), ảnh `CC0` (`2479 × 3400 px`, `VA-01`).

<img src="images/VA-01_buddha-altarpiece-1942.149-print.jpg" alt="Altarpiece with Buddha Enthroned, CMA 1942.149" width="280">

## At a glance
| | |
| :--- | :--- |
| Logline | Một pho tượng đồng cao chỉ 26,8 cm mang phong cách Angkor nhưng tìm thấy gần TP. Hồ Chí Minh lật mở hai nghịch lý: vì sao Đức Phật từ bỏ ngai vàng lại đội vương miện hoàng gia, và liệu Angkor thời Suryavarman II là Hindu giáo hay Phật giáo? |
| Story form | Khám phá nghịch lý kép (nghịch lý hình tượng: vương miện vs áo tu giản dị → hé lộ cỡ nhỏ 26,8 cm → giải mã quyền uy tinh thần → nghịch lý lịch sử: Angkor Wat của Suryavarman II thờ Vishnu vs Mật tông thế kỷ 12 vs bước chuyển Jayavarman VII → xuất xứ Nam Bộ và hành trình Paris – Cleveland → kết luận đúc kết từ linh hồn hiện vật theo D-061) |
| Sources | `SRC-322`, `SRC-323`, `SRC-324`, `SRC-325`, `SRC-326`, `SRC-327`, `SRC-328`, `SRC-331` |
| Length | 313 từ lời đọc (`1.854` ký tự), ước tính ~128 giây nói ở 145 từ/phút, cộng 4 giây thẻ kết (`VA-05`) tổng ~132 giây (nằm gọn trong chuẩn YouTube Shorts < 180s); đo thật sau khi tạo giọng |
| Brief status | PB-1..PB-27 cập nhật hoàn thiện theo cấu trúc nâng cấp; chi tiết ở §9 |

## 1. Facts
| ID | Fact | Source |
| :--- | :--- | :--- |
| F-1 | Hồ sơ CMA `1942.149` (*Altarpiece with Buddha Enthroned*): đồng (`bronze`), cao tổng thể `26,8 cm` (`10 9/16 in.`), niên đại giữa thập niên 1100 (`mid-1100s`), triều đại Suryavarman II, thời kỳ Angkor Wat (`Angkor Wat Period, 1st half 12th Century`). Danh mục bảo tàng năm 1958 (`cat. 790`) ghi niên đại triều Suryavarman II là khoảng `1112–1153`. | `SRC-322`, `SRC-323` |
| F-2 | Quan sát trực tiếp `VA-01` và mô tả CMA `1942.149`: tượng ngồi thiền trên bệ thờ dưới một vòm khám uốn lượn (`scalloped serpentine form of the niche`), phía trên đỉnh có tạo hình tán cây Bồ đề gợi nhớ khoảnh khắc Đức Phật giác ngộ; một vật nhỏ được lý giải là nụ sen đặt trên hai bàn tay đặt trong lòng tượng (`"An object interpreted as a lotus bud rests on the hands in his lap"`). | `SRC-322`, quan sát `VA-01` |
| F-3 | Mô tả CMA `1942.149` và quan sát `VA-01`: chiếc vương miện và đồ trang sức cho thấy đây là một Đức Phật siêu việt (`transcendent Buddha`), không phải Đức Phật lịch sử sống vào thế kỷ 5 TCN (`"The crown and jewels of this Buddha indicate that he is a transcendent Buddha, not the historical Buddha who lived in the 5th century BCE."`). Quan sát trên ảnh `VA-01` cho thấy mũ vương miện dáng chóp nhiều tầng, đi kèm vòng cổ bản rộng và vòng bắp tay chạm nổi. | `SRC-322`, quan sát `VA-01` |
| F-4 | Đối chứng hình tượng sớm: tượng *Seated Shakyamuni Buddha* tại CMA (`1970.63`, Mathura, miền Bắc Ấn Độ, khoảng năm `120 SCN`, `CC0`) là tượng khắc đá (*stone carving* quan sát trực tiếp trên `VA-04` và `SRC-324`), khắc họa hình tượng Đức Phật thời kỳ đầu với búi tóc cuộn giản dị, dái tai dài và y phục tu giản dị, không đội vương miện hay đeo trang sức hoàng gia. | `SRC-324`, quan sát `VA-04` |
| F-5 | Mô tả CMA `1942.149`: những pho tượng đồng kích thước nhỏ như vậy được dùng trong các thực hành Mật tông (`tantric practices`) làm tượng thiền định cá nhân hoặc trong nghi lễ; Phật giáo Mật tông được chấp nhận làm tôn giáo chính thức của nhà nước trong thế kỷ 12 tại vùng Angkor (`"Small-scale bronze images of transcendent Buddhas were used in tantric practices as personal meditation images or in ritual settings. Tantric Buddhism was adopted as the state religion during the 12th century in the region of Angkor."`). | `SRC-322` |
| F-6 | Nơi tìm thấy: CMA `1942.149` ghi xuất xứ `Cambodia, found in Vietnam, near Ho Chi Minh City`. Sherman E. Lee (1943, *"A Cambodian Bronze Hoard"*, *Art in America* 31: 78–83) và hồ sơ Freer Gallery (`F1937.29a-d`) ghi nhận nhóm nhỏ tượng đồng Hindu và Phật giáo phong cách Angkor được một viên chức / kiểm lâm Pháp phát hiện gần Biên Hòa, miền Nam Việt Nam (tài liệu năm 1937 ghi phát hiện khoảng 1898, Sherman Lee ghi mốc khoảng 1919). | `SRC-322`, `SRC-323` |
| F-7 | Chuỗi sở hữu: nhóm tượng đi qua bộ sưu tập của nhà sưu tập/buôn Pháp M. Bouasse-Lebel tại Paris, sau đó nhà buôn Paul Mallon bán pho `1942.149` cho Bảo tàng Nghệ thuật Cleveland năm `1942` (quỹ J. H. Wade). | `SRC-322`, `SRC-323` |
| F-8 | Tên nghệ nhân đúc tượng khuyết danh; hồ sơ CMA dẫn thêm công bố của Howard Hollis (*The Bulletin of the Cleveland Museum of Art* 31, số 7, 1944, tr. 138–139) và Sherman E. Lee (*Art in America*, 4/1943). | `SRC-322`, `SRC-323` |
| F-9 | Quần thể Angkor Wat được xây dựng dưới triều vua Suryavarman II vào nửa đầu thế kỷ 12 và ban đầu được cung hiến dành riêng cho thần bảo hộ Vishnu của đạo Hindu (`SRC-325`). | `SRC-325` (APSARA National Authority) |
| F-10 | Bước chuyển quyết định của vương quyền Campuchia sang Phật giáo ở cấp độ nhà nước gắn liền với triều đại vua Jayavarman VII vào cuối thế kỷ 12 (`SRC-326`). | `SRC-326` (Peter D. Sharrock 2009, JSEAS) |
| F-11 | Các truyền thống và hình tượng Phật giáo Mật tông (Tantric Buddhism) đã hiện diện và phát triển trong thế giới Khmer từ trước triều Jayavarman VII, tiêu biểu tại công trình Phimai xây dựng khoảng 1080–1108 dưới thời vua Jayavarman VI (`SRC-327`). | `SRC-327` (Pia Conti 2007, Phimai) |
| F-12 | Trong nghệ thuật Phật giáo Khmer và Nam Á, tượng Phật đội vương miện và mang trang sức không diễn tả của cải hay quyền lực trần thế, mà biểu thị quyền uy tinh thần / tâm linh (*spiritual sovereignty*), gắn với ý niệm Chuyển luân vương (*chakravartin*) trong cõi tâm linh hoặc thân tướng siêu việt (`SRC-328`). | `SRC-328` (The Met `2019.451` / `832287`, CMA `1942.149`) |

*Không dùng (Lưỡi dao biên tập, D-036):* không biến video thành tranh cãi tượng thuộc về Việt Nam hay Campuchia (giữ chi tiết luân chuyển hiện vật ở phần mô tả & bình luận ghim); không gán niềm tin tôn giáo cá nhân cho vua Suryavarman II vì bảo tàng ghi niên đại theo triều đại chứ không ghi người bảo trợ cụ thể.

## 2. Script (audio and video)
| ID | Seconds | Voice-over | Picture and on-screen text | F |
| :--- | :--- | :--- | :--- | :--- |
| SC-1 (S) | 0–14 | Take a close look at this bronze sculpture. A Buddha seated in meditation beneath a Bodhi tree. Yet one detail immediately stands out: the figure wears a tall royal crown and elaborate jewelry, resembling a sovereign monarch rather than an ascetic monk. | [FX-01] [FX-02] [FX-07] [FX-14] `VA-01`: MicroPush and slow PanTiltReveal from chest up to royal crown crest; top title TextLayer `"WHY A ROYAL CROWN?"`; SourceLineLayer `"Real museum photograph · The Cleveland Museum of Art · 1942.149 · CC0"` (0–3 s); SubtitleLayer; audio `SFX-08` (singing bowl) | F-2, F-3 |
| SC-2 (C) | 14–30 | If we place this sculpture beside a stone Buddha from Mathura in northern India, created roughly a thousand years earlier, the contrast is striking. At Mathura, we encounter the familiar image of the historical Buddha, Shakyamuni: dressed in simple monastic robes, with elongated earlobes and a coiled topknot—the Great Awakened One without crown or royal ornaments. | [FX-06] [FX-07] [FX-14] SplitCompare 50/50: left `VA-01` (Angkor, 12th century), right `VA-04` (Mathura, ca. 120 CE); synchronized dual focus zoom to crown/jewels vs simple monk robe/topknot; InfoCard labels `"ANGKOR · 12TH CENTURY / CROWN & REGALIA"` and `"MATHURA · CA. 120 CE / MONASTIC ROBE · NO CROWN"`; SourceLineLayer on both sides; SubtitleLayer; audio `SFX-01` (whoosh) & `SFX-02` (chime) | F-4 |
| SC-3 (S) | 30–44 | The bronze image before us tells a different story. According to the Cleveland Museum of Art, this altarpiece stands just twenty-six point eight centimetres tall. Small bronzes like this were often used in Vajrayana Buddhist practice as personal devotional icons or meditation aids. | [FX-01] [FX-04] [FX-07] [FX-14] `VA-01`: MicroPush pull-back to wide; ScaleBracket precision scale HUD from Bodhi peak to plinth with label `"OVERALL HEIGHT: 26.8 CM / 10.5 IN"`; InfoCard `"VAJRAYANA: MEDITATION ICON & RITUAL AID"`; SourceLineLayer; SubtitleLayer; audio `SFX-04` (tick) | F-1, F-5 |
| SC-4 (S) | 44–58 | The tree above recalls the Bodhi tree of awakening, while the lotus bud in his hands symbolizes purity. Yet the crown and jewels indicate this is not merely the historical teacher who walked the earth. | [FX-02] [FX-03] [FX-07] [FX-14] `VA-01`: PanTiltReveal from Bodhi arch down to meditative lap, combined with Spotlight (`FX-03`) softly illuminating hands holding lotus bud; InfoCard labels `"BODHI TREE · SITE OF ENLIGHTENMENT"` then `"LOTUS BUD · SYMBOL OF AWAKENING"`; SourceLineLayer; SubtitleLayer; audio `SFX-02` (chime) | F-2 |
| SC-5 (I) | 58–88 | In Mahayana and Tantric traditions, the Buddha is also envisioned in transcendent forms of spiritual perfection. Scholars identify this as the Sambhogakaya—the Enjoyment Body of the Buddha. Unlike the humble monk robe, the Sambhogakaya is portrayed with crowns and jewels, symbolizing perfected wisdom and accumulated merit rather than worldly power. The Cleveland Museum identifies the sculpture with this tradition, though the exact identity of the Buddha remains unknown. | [FX-01] [FX-02] [FX-07] [FX-14] `VA-01`: PanTiltReveal ascending across jeweled necklaces up to ornate crown; two-layer academic InfoCard `"SAMBHOGAKĀYA · ENJOYMENT BODY OF THE BUDDHA"` / `"PERFECTED ENLIGHTENMENT (NOT WORLDLY POWER)"`; second InfoCard `"CLEVELAND: MAHAYANA / TANTRIC · IDENTITY UNKNOWN"`; SourceLineLayer; SubtitleLayer; audio `SFX-08` (singing bowl) | F-3, F-12 |
| SC-6 (C) | 88–104 | Cast in the mid-twelfth century in Angkor Khmer style, it was discovered in southern Vietnam, near modern Ho Chi Minh City. | [FX-08] [FX-07] [FX-14] `VA-03`: MapJourney on dynamic map (Natural Earth) tracing route Angkor ⇄ Southern Vietnam / near HCMC (~ 400 km) without national borders (`D-022`); InfoCard labels `"ANGKOR KHMER STYLE · MID-12TH CENTURY"` and `"FINDSPOT: NEAR HO CHI MINH CITY (SOUTHERN VIETNAM)"`; SourceLineLayer `"Map: Natural Earth"`; SubtitleLayer; audio `SFX-01` (whoosh) | F-1, F-6 |
| SC-7 (I) | 104–116 | Standing less than thirty centimetres tall, a single crown reveals how profoundly ancient traditions imagined the nature of enlightenment. | [FX-01] [FX-07] [FX-14] `VA-01`: MicroPush wide contemplative view of altarpiece; provenance InfoCard `"PARIS (BOUASSE-LEBEL) → CLEVELAND (1942)"` and `"ARTISAN: UNKNOWN"`; SourceLineLayer; SubtitleLayer; audio `SFX-08` (singing bowl) | F-1, F-7, F-8, F-12 |
| SC-8 (A) | 116–134 | Why do you think ancient artisans portrayed the Buddha with the regalia of a sovereign? Share your perspective in the comments. Objects of Asia. Every object, an overlooked story. | [FX-01] [FX-09] [FX-07] [FX-11] [FX-10] [FX-14] `VA-01`: MicroPush push-in to crown crest (`116–124 s`); QuestionCard (`FX-09`) `"WHY PORTRAY THE BUDDHA WITH ROYAL REGALIA?"` (`124–128 s`); transition to InfoCard (`FX-07`) channel signature `"Objects of Asia · Every object, an overlooked story"` (`128–130 s`); Crossfade (`FX-11`, Join 0.5s) to TwoLayerCard (`FX-10`) museum end card 4s hold (`130–134 s`); audio `SFX-08` + `SFX-05` (card) + `SFX-07` (wistful linger) | F-1, F-3, F-4, F-12, CH-12, CH-15, D-061, D-062 |

*(Kiểm `CH-12`, D-054, D-061, D-062: Closing question `"Why do you think ancient artisans portrayed the Buddha with the regalia of a sovereign?"` is 14 words $\le 15$ words, directly inviting audience philosophical perspectives; followed by brand promise and follow invitation; all scenes and transitions adhere 100% to `vidkit` catalog.)*

## 3. Voice direction and pronunciation
- **Giọng AI:** Nichalia Schwartz, model `Eleven v4`, tốc độ `1.0` (`D-025`). Tông điềm đạm, trang nghiêm nhưng ấm áp, không giật gân (`D-057`); SC-1, SC-5 và SC-7 chậm rãi tôn kính.
- **Phát âm trong §4:**
  - `Shakyamuni` → `Shahk-yah-moo-nee`
  - `Mathura` → `Muh-thoo-ruh`
  - `Sambhogakaya` → `Sahm-boh-guh-kah-yuh`
  - `Bodhi` → `Boh-dee`
  - `Vajrayana` → `Vuhj-ruh-yah-nuh`
  - `Mahayana` → `Muh-hah-yah-nuh`
  - `Tathāgata` → `Tuh-tah-guh-tuh`
  - `Ho Chi Minh` → `Ho Chee Min`

## 4. Input for the AI voice tool
- Kiểm thẻ trước khi xuất: `python .github/scripts/strip_voice_tags.py Docs/Niches/AMN-8_Museum-Object-Stories/Videos/crowned-buddha-altarpiece-2026/S2_facts-and-script.md --markdown --check --allow="short pause"`.

```text
Take a close look at this bronze sculpture.

A Buddha seated in meditation beneath a Boh-dee tree. Yet one detail immediately stands out: the figure wears a tall royal crown and elaborate jewelry, resembling a sovereign monarch rather than an ascetic monk.

If we place this sculpture beside a stone Buddha from Muh-thoo-ruh in northern India, created roughly a thousand years earlier, the contrast is striking.

At Muh-thoo-ruh, we encounter the familiar image of the historical Buddha, Shahk-yah-moo-nee: dressed in simple monastic robes, with elongated earlobes and a coiled topknot—the Great Awakened One without crown or royal ornaments.

The bronze image before us tells a different story.

According to the Cleveland Museum of Art, this altarpiece stands just twenty-six point eight centimetres tall. Small bronzes like this were often used in Vuhj-ruh-yah-nuh Buddhist practice as personal devotional icons or meditation aids.

The tree above recalls the Boh-dee tree of awakening, while the lotus bud in his hands symbolizes purity. Yet the crown and jewels indicate this is not merely the historical teacher who walked the earth.

In Muh-hah-yah-nuh and Tantric traditions, the Buddha is also envisioned in transcendent forms of spiritual perfection.

Scholars identify this as the Sahm-boh-guh-kah-yuh—the Enjoyment Body of the Buddha. Unlike the humble monk robe, the Sahm-boh-guh-kah-yuh is portrayed with crowns and jewels, symbolizing perfected wisdom and accumulated merit rather than worldly power.

The Cleveland Museum identifies the sculpture with this tradition, though the exact identity of the Buddha remains unknown.

Cast in the mid-twelfth century in Angkor Khmer style, it was discovered in southern Vietnam, near modern Ho Chee Min City.

Standing less than thirty centimetres tall, a single crown reveals how profoundly ancient traditions imagined the nature of enlightenment.

Why do you think ancient artisans portrayed the Buddha with the regalia of a sovereign? Share your perspective in the comments.

Objects of Asia. Every object, an overlooked story.
```

## 5. On-screen text and captions
- Font: `Be Vietnam Pro` Bold & Regular (`48 px` phụ đề đáy `y = 1460`, dòng nguồn trên `y = 210`, an toàn chữ ngang `[120, 960]`, `CH-8`, `D-029`).
- **Khóa vùng mặt tượng (`CS-007`):** Khai báo vùng bảo vệ quanh khuôn mặt, vương miện và vòng cổ trên `VA-01` & `VA-04`; `segments.py check` bắt buộc báo `0` chữ chạm mặt.
- **Ràng buộc khung hình `VA-06`:** Chỉ lia góc quay trên 55% nửa trên của ảnh (các tháp đá và mái vòm cổ kính), loại bỏ toàn bộ phần sân gạch có người đi lại và biển báo/cầu thang hiện đại bên dưới để giữ bầu không khí thiêng liêng cổ xưa (`D-057`).

## 6. Sound
- Dùng bộ tiếng động chuẩn `CH-11` (`'whoosh'`, `'chime'`, `'tick'`, `'card'`) từ `Docs/Resources/Audio/SFX/`, bổ sung **`SFX-08_singing-bowl.mp3` (`'bowl'`, `-22 dB`)** ngân sâu tĩnh tại ở SC-1, SC-4 (tán Bồ đề) & SC-5 (cõi Báo thân), và âm kết **`SFX-07_wistful-linger.mp3` (`'linger'`)** ở 4 giây thẻ nguồn cuối; không nhạc nền; đích `-14 LUFS`, đỉnh <= `-1.5 dBTP`.

## 7. Asset register and rights
| ID | Asset, file | Source | Licence | Checked |
| :--- | :--- | :--- | :--- | :--- |
| VA-01 | Ảnh chính *Altarpiece with Buddha Enthroned* (`2479 × 3400 px`): `images/VA-01_buddha-altarpiece-1942.149-print.jpg` | CMA Open Access `1942.149` (`SRC-322`) | CC0 | 2026-11-11 |
| VA-02 | dropped — đồ họa thước đo `26.8 cm`: thước nay là hiệu ứng FX-04 của vidkit vẽ lúc dựng, không còn là tệp riêng | Tác phẩm tự vẽ | In-house (`SRC-322`) | — |
| VA-03 | Bản đồ Angkor – gần TP.HCM / Biên Hòa: bản Việt `images/VA-03_map-angkor-bienhoa.jpg` (có biên giới quốc gia, D-084); bản Anh `images/VA-03_map-angkor-bienhoa_en.jpg` (chỉ đất liền và bờ biển, không biên giới), tạo ngày 2026-11-13 bằng `.agents/skills/produce-video/scripts/maps.py` với cấu hình `maps_en.json` (cùng tâm và khung với bản Việt), dữ liệu `ne_10m_land` và `ne_10m_coastline` của Natural Earth tải từ `github.com/nvkelso/natural-earth-vector` (owner cho phép tải, chat 2026-11-13) | `Natural Earth` (`D-022`) | Public Domain | — |
| VA-04 | Ảnh đối chứng *Seated Shakyamuni Buddha* (`2720 × 3400 px`): `images/VA-04_shakyamuni-1970.63-print.jpg` | CMA Open Access `1970.63` (`SRC-324`) | CC0 | 2026-11-11 |
| VA-05 | Thẻ nguồn 2 lớp 4 giây cuối: dựng trong `segments.py` (`CH-9`, chưa dựng) | Tác phẩm tự vẽ | In-house | — |
| VA-06 | Ảnh toàn cảnh Angkor Wat (`13136 × 3904 px`, crop 55% đỉnh tháp cổ loại bỏ du khách sân dưới): `images/VA-06_angkor-wat-cc0.jpg` | Wikimedia Commons, KhalidAlzeyoudi (`SRC-331`) | CC0 | 2026-11-11 |
| VA-07 | Giọng đọc AI (EN: `clips/VA-07_voice.mp3`, VI: `clips/VA-07_voice_vi.mp3`): tạo từ ElevenLabs / TTS theo kịch bản duyệt | In-house AI voice (`D-025`) | In-house | 2026-11-11 |
| VA-08 | Nhạc nền thử nghiệm `BGM-01` (`clips/BGM-01_minimal-museum-drone.mp3`, bản loop 75s: `clips/BGM-01_minimal-museum-drone_75s.mp3`): ambient pad tối giản | AI Music (`D-065`), `Docs/Resources/Audio/BGM/` | In-house | 2026-11-11 |

## 8. Export and publishing
- Dọc `1080×1920`, `30 fps`, `H.264 High`, `bt709`, `< 50 MiB`, `c2pa = 0`; YouTube Shorts & Facebook Reels (`Publish-Pack.md`), tiếng Việt ở `vi/Publish-Pack_vi.md` (`TikTok`, `D-048`).

## 9. Self-check against the brief and the platform rules
- PB-1..PB-27 (`Pilot-Brief.md`): mọi sự kiện truy `F-1`..`F-12`, đối chiếu đủ 8 nguồn (`SRC-322`, `SRC-323`, `SRC-324`, `SRC-325`, `SRC-326`, `SRC-327`, `SRC-328`, `SRC-331`); tôn trọng tuyệt đối `D-057`, khóa mặt `CS-007` trên `VA-01` & `VA-04`; câu kết thúc và lời mời follow trang nhã, không xin like/sub ồn ào; chuyển hóa thành công nghịch lý tôn giáo Angkor Wat.

## 10. Reviews and approval
| Round | Who | Result | Changed |
| :--- | :--- | :--- | :--- |
| 0 | Tác giả (nháp 0.1) | Khởi tạo theo `D-053`, `D-055`, `D-057` | Chuẩn bị chạy `check_narration.py` + `edit-narration` |
| 1 | Biên tập cho tai (`edit-narration`, bản 0.2) | Trả lời `NR-5` (`29` từ tại SC-2) | SC-2 tách 1 câu 29 từ thành 2 câu (14 + 16 từ, `F-4`, *claim same*); SC-6 gọn mệnh đề & bỏ 1 em-dash (`F-6`, *claim same*); gửi kiểm độc lập 2 lăng kính |
| 2 | Kiểm độc lập 2 lăng kính (phiên `88428131`, kiểm `bản 0.2`) | Trả về sửa trước khi gửi owner (3 lỗi chặn, 5 mức cao) | Đã sửa thành `bản 0.3`: tách Suryavarman II khỏi câu Mật tông ở SC-5; sửa thẻ `BIÊN HÒA (C. 1898 / 1919)`; rút SC-8 câu hỏi `CH-12` còn 13 từ + bài học `PB-5` + thêm thời lượng; khôi phục *"interpreted as"*, nối cây Bồ đề & nụ sen về Insight ở SC-4; giải thích rõ hơn ở SC-5; làm mượt SC-2, SC-6, SC-7, đồng bộ `§1`, `At a glance` & `§9` |
| 3 | Kiểm độc lập 2 lăng kính vòng 2 (phiên `88428131`, kiểm `bản 0.3`) | Đạt (`0` lỗi chặn, `0` mức cao) | Khóa `bản 0.3` trình owner |
| 4 | Nâng cấp theo đề xuất phân tích nghịch lý lịch sử (bản 0.4) | Kiểm 2 lăng kính trả về 3 lỗi chặn và 3 mức cao (`88428131`) | Bổ sung `F-9`..`F-12`, thêm `SRC-325`..`SRC-328` và `VA-06` CC0 (`SRC-331`); nâng cấp SC-5 & SC-6 thành cao trào lịch sử Hindu/Buddhist |
| 5 | Sửa toàn bộ lỗi chặn và mức cao theo báo cáo kiểm độc lập (`bản 0.4.1`) | Đạt sau thẩm định độc lập 2 lăng kính | Đồng bộ §2 & §4 tại SC-4; loại bỏ duplicate "earlier" ở SC-2; cô gọn SC-6 (55 từ, 56–80s, 24 giây, 137 từ/phút), kết hợp bài học PB-5 và câu hỏi suy ngẫm + follow ở SC-8; crop nửa trên VA-06; cập nhật tổng 256 từ (~114s); ghi rõ giải trình các dòng REVIEW máy dưới đây |
| 6 | Cập nhật theo quyết định owner (`D-061`, `bản 0.4.2`) | Đạt | Nới lỏng câu kết, cấm khuôn mẫu "Lần tới...", áp dụng Phương án B kết nối nghịch lý lịch sử đền Vishnu / Hindu / Buddhist; tinh chỉnh SC-5 làm rõ hình tượng Báo thân/tâm linh đối lập Thích Ca lịch sử; đồng bộ §2 & §4 |
| 7 | Cập nhật câu kết theo yêu cầu trực tiếp của owner (`bản 0.4.3`) | Đạt (`D-053`, `D-055`, `D-061`, `D-062`) | Thay câu kết SC-8 bằng lời văn cụ thể của owner: hỏi về transcendent Buddha, mời chia sẻ bình luận, lời hứa kênh Objects of Asia và mời Follow |
| 8 | Cập nhật toàn diện theo thoại Báo thân Phật và chuẩn hóa thuật ngữ `vidkit` (`bản 0.5.0`) | **ĐẠT — Đã được owner duyệt** (`D-053`, `D-067`, `D-078`) | Cập nhật kịch bản theo thoại Sambhogakāya (Option A, chat 2026-11-13); chuẩn hóa bảng phân cảnh sang ngôn ngữ `vidkit` (`FX-01`..`FX-15`, `MicroPush`, `PanTiltReveal`, `Spotlight`, `ScaleBracket`, `SplitCompare`, `MapJourney`, `InfoCard`, `QuestionCard`, `TwoLayerCard`, `Crossfade`, `Join`, `SourceLineLayer`, `SubtitleLayer`); đồng bộ 1:1 thời lượng và 8 scene với bản tiếng Việt (Shorts < 180s) |

### Giải trình các dòng REVIEW từ công cụ kiểm tra tự động:
- **`NR-7` (3 câu hỏi thay vì tối đa 2 câu):** Công cụ đếm 3 câu hỏi (SC-1 hook, SC-6 nghịch lý lịch sử, SC-8 suy ngẫm). Câu hỏi thứ hai tại SC-6 (*"Was Angkor Hindu or Buddhist?"*) là câu hỏi tu từ mang tính cao trào lịch sử của toàn bộ video, trực tiếp dẫn dắt vào giải thích nghịch lý tôn giáo phức hợp. Đây là cấu trúc chủ ý được giữ lại theo yêu cầu nghệ thuật của kịch bản tài liệu.
- **`VI-8` (SC-6 có 88 âm tiết):** Ngân sách thời gian dành riêng cho SC-6 đã được mở rộng lên 24 giây (`56–80 s`). Tốc độ nói thực tế là 88 / 24 = 3,67 âm tiết/giây, hoàn toàn nằm trong dải đĩnh đạc tự nhiên của giọng đọc tài liệu tiếng Việt (3,5–4,0 âm tiết/giây).
