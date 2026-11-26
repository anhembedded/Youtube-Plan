# 05b — Chỉ dẫn Sản xuất Giọng đọc (Voice Production · Bản dài 16:9 Tiếng Anh)

<!-- SCHEMA: VOICE_PRODUCTION_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANGUAGE, VOICE_ACTOR, TTS_MODEL, DATE, STATUS -->
- **Video:** How Persian Art Hid Inside Tang China & Nara Japan (`silk-road-persia-tang-nara-2026`)
- **Định dạng:** Bản dài 16:9 (`10:30` = `630 s`)
- **Ngôn ngữ:** Tiếng Anh (`en`, `International-EN`)
- **Giọng đọc chuẩn kênh (`[D-025]`):** **Nichalia Schwartz** (`ElevenLabs Voice ID` theo cấu hình `AMN-8/pack.json`)
- **Mô hình TTS (`[D-025]` · `[SRC-153]`):** **Eleven v4 (`eleven_v4`)** — *Cấm thẻ SSML `<break>` hoặc thẻ đếm giây tự chế `[pause x.xs]` trong văn bản TTS*
- **Ngày lập:** 2026-11-26 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-5` (đồng hành cùng `05_SCRIPT.md`)
- **Trạng thái:** 🟢 Pass (QG-5) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Bản sắc Diễn xuất & Thông số Giọng AI (`Persona, Tone & Eleven v4 Settings`)

- **Hình tượng giọng kể (`CH-8`, `D-034`, `D-118`):** Một giám tuyển hoặc sử gia điềm tĩnh đang đứng cạnh người xem trước tủ kính bảo tàng ánh sáng trầm — tò mò, chính xác, ấm áp và biết dừng đúng lúc khi vật chứng tự cất tiếng. Không đọc như phát thanh viên tin tức gấp gáp, không lên gân kịch tính kiểu trailer.
- **Tỷ lệ năng lượng cảm xúc:**
  - *`80%` Trò chuyện quan sát vật lý (`SEQ-01`–`SEQ-03`, `B16`–`B18`, `B20`–`B23`):* Nhịp vừa phải (`~138–140` WPM), âm vực trung-trầm gần micro, nhấn rõ động từ hành động và chi tiết chất liệu (*lacquered wood*, *mercury gilding*, *two-point brace*).
  - *`20%` Lắng đọng nhận thức (`B08` cuối đoạn chén bạc & `B19` cao trào đàn hạc *kugo*):* Hạ nhẹ tốc độ xuống `~130–135` WPM, kéo dài nguyên âm cuối câu trước khoảng lặng `video-retime` ở `B08` (`1.5 s`) và `B20` (`2.0 s`).
- **Thiết lập tham chiếu Eleven v4 (`AMN-8`):**
  - `Stability`: `0.55`
  - `Similarity Boost`: `0.78`
  - `Style`: `0.15`
  - `Speed`: `0.97` – `1.00` (mục tiêu `~140` WPM)

---

## 2. Từ điển Phát âm Chuẩn hóa — `100%` Danh từ riêng & Thuật ngữ (`Pronunciation Lexicon`)

| Từ / Cụm từ trong Kịch bản | Nguồn gốc | Phiên âm IPA chuẩn (`/…/`) | Gợi ý nhấn trọng âm cho Kiểm thính (`Layer 7–8`) |
| :--- | :---: | :---: | :--- |
| **Nara** | Nhật Bản | `/ˈnɑːrə/` | Âm `ah` mở ở cả hai âm tiết, trọng âm đầu (`NAH-ruh`). |
| **Gigaku** | Nhật Bản | `/ˈɡiːɡɑːkuː/` | `g` cứng như *go* (`GEE-gah-koo`), không đọc *ji-*. |
| **Nihon shoki** | Nhật Bản | `/niːˈhoʊn ˈʃoʊki/` | `nee-HOHN SHOH-kee`. |
| **Mimashi** | Triều Tiên / Nhật | `/miˈmɑːʃi/` | `mee-MAH-shee`. |
| **Horyuji** (`Hōryūji`) | Nhật Bản | `/hoʊˈrjuːdʒiː/` | `hoh-RYOO-jee`. |
| **Shotoku** (`Shōtoku`) | Nhật Bản | `/ˈʃoʊtoʊkuː/` | `SHOH-toh-koo`. |
| **Todai-ji** (`Tōdai-ji`) | Nhật Bản | `/ˈtoʊdaɪdʒiː/` | `TOH-dye-jee`. |
| **Shomu** (`Shōmu`) | Nhật Bản | `/ˈʃoʊmuː/` | `SHOH-moo`. |
| **Komyo** (`Kōmyō`) | Nhật Bản | `/ˈkoʊmjoʊ/` | `KOH-myoh`. |
| **Shoso-in** (`Shōsō-in`) | Nhật Bản | `/ˈʃoʊsoʊ.iːn/` | Ngắt nhẹ trước *in* (`SHOH-soh-een`). |
| **Kentoshi** (`Kentōshi`) | Nhật Bản | `/kɛnˈtoʊʃi/` | `ken-TOH-shee`. |
| **Kugo** | Nhật Bản | `/ˈkuːɡoʊ/` | `KOO-goh`. |
| **Sasanian** | Ba Tư cổ | `/səˈseɪniən/` | `suh-SAY-nee-uhn`. |
| **Taq-e Bostan** (`Ṭāq-e Bostān`) | Ba Tư cổ | `/tɑːk eɪ bɒsˈtɑːn/` | `TAHK-eh bos-TAHN`. |
| **Yazdegerd** | Ba Tư cổ | `/ˈjæzdəɡɜːrd/` | `YAZ-duh-gurd`. |
| **Peroz** (`Pērōz`) | Ba Tư cổ | `/piːˈroʊz/` | `pee-ROHZ`. |
| **Narseh** | Ba Tư cổ | `/nɑːrˈsɛh/` | `nar-SEH`. |
| **Sogdian** | Trung Á | `/ˈsɒɡdiən/` | `SOG-dee-uhn`. |
| **Samarra** (`Sāmarrā`) | Iraq | `/sɑːˈmærə/` | `sah-MAR-uh`. |
| **Nishapur** (`Nīšāpūr`) | Iran | `/niːʃɑːˈpʊər/` | `nee-shah-POOR`. |
| **Chang'an** | Trung Quốc | `/tʃɑːŋˈɑːn/` | `chahng-AHN`. |
| **Luoyang** | Trung Quốc | `/lwɔːˈjɑːŋ/` | `lwoh-YAHNG`. |
| **Xi'an** | Trung Quốc | `/ʃiːˈɑːn/` | `shee-AHN`. |
| **Xinjiang** | Trung Quốc | `/ʃɪnˈdʒjɑːŋ/` | `shin-JYAHNG`. |
| **Dunhuang** | Trung Quốc | `/dʊnˈhwɑːŋ/` | `doon-HWAHNG`. |
| **Yangzhou** | Trung Quốc | `/jɑːŋˈdʒoʊ/` | `yahng-JOH`. |
| **Sancai** | Trung Quốc | `/ˈsɑːntsaɪ/` | `SAHN-tsye`. |
| **Hu** *(thương nhân Hồ)* | Trung Quốc | `/huː/` | `HOO`. |
| **JAANUS** | Học thuật | `/ˈdʒɑːnəs/` | `JAH-nuhs`. |
| **Bo Lawergren** | Học giả | `/boʊ ˈlɑːvərɡrɛn/` | `boh LAH-ver-gren`. |
| **Edwin Pulleyblank** | Học giả | `/ˈɛdwɪn ˈpʊliblæŋk/` | `ED-win PULL-ee-blank`. |
| **Toh Sugimura** | Học giả | `/toʊ suːɡiˈmʊərə/` | `toh soo-gee-MOO-rah`. |

---

## 3. Quy ước Ngắt nhịp & Ghi chú `video-retime` tách riêng khỏi TTS (`[SRC-153]`)

| Mã Khoảng lặng / Ranh giới | Vị trí Sau Câu | Thời lượng Im lặng (`Room Tone -36 dB`) | Mục đích & Tác vụ `video-retime` |
| :--- | :---: | :---: | :--- |
| **Khoảng lặng 1** | Cuối phần đầu `B08` (`"...around a Persian goblet frame."`) | **`1.5 s`** | Chèn `1.5 s` giữ Room Tone `-36 dB` giữa Track A và Track B bằng `video-retime` để mắt soi cận hoa văn chạm bạc trước khi chuyển sang dàn nhạc. |
| **Khoảng lặng 2** | Cuối cao trào `B19` (`"...still survives intact in Japan."`) | **`2.0 s`** | Chèn `2.0 s` giữ Room Tone `-36 dB` giữa Track B và Track C ngay sau phát hiện Bo Lawergren trước khi `B20` mở mạch hai chiều TK 9. |
| **Thẻ Kết Im lặng `FX-21`** | Cuối `B23` (`"...from somewhere far away?"` → hết video) | **`3.5 s`** | **Không VO, không SFX (`D-156`)**: kết thúc Track C trước `3.5 s` cuối cùng của video trên thẻ `FX-21`. |

---

## 4. Văn bản Thu âm Sạch Gửi Eleven v4 (Pure TTS Blocks — Khớp 1:1 với `05_SCRIPT.md`, `1,247` từ)

### Track A — `SEQ-01` & `SEQ-02` đến giữa `B08` (Trước Khoảng lặng 1 `1.5 s` · `430` từ)

```text
Ancient Persia rarely comes to mind inside an eighth-century Japanese gallery. Yet performers in Nara once wore this painted wooden mask over their entire heads. Cleveland Museum curators identify the role as Young Persian Boy, a character who mimes prayers toward the Buddha. The title describes the performer on stage, not the person who carved the mask.

That Nara mask does not stand alone. Place an eighth-century Chinese silver cup beside it, and the same western thread begins to appear. None of these objects needs to have been made in Persia. Chinese and Japanese workshops adopted foreign subjects, forms, and instruments, then reworked them into local traditions. How did those western forms take root in Tang China and Nara Japan, and survive centuries afterward?

Behind its painted surface, this was no flat ornament. Carved hollow from lightweight wood, the twenty-eight-centimeter shell covered an actor's entire head like a helmet. Openings at the eyes, nostrils, and mouth allowed performers to see and breathe. It anchored gigaku, a temple dance. Some surviving gigaku masks were nearly four times larger than a human head.

An eighth-century court chronicle, the Nihon shoki, records how the art reached Japan. In six twelve, a Korean performer named Mimashi arrived after learning the repertoire in southern China. Temple troupes later paraded behind flutes, gongs, and drums while masked players acted.

Art historians have long noted that this high nose bridge and deeply cut eye sockets recall Persian or Indian figures. Those features suggest artistic influence rather than proof of ancestry. Even so, surviving evidence stays limited. Scripts are lost, and carvers remain unknown—so our trail turns west toward Tang China's capital, Chang'an.

There the story narrows from a giant mask to a silver cup scarcely nine centimeters tall. Made in early eighth-century Tang China, this stem cup resembles a small wine goblet lined with gold. Tang elites used vessels like it for wine and tea. Museum records note that goblet-shaped stem cups had flourished earlier in Persia's pre-Islamic Sasanian world.

Museums in Cleveland and New York still preserve examples of those earlier Iranian vessels. Between four hundred and six hundred, Sasanian workshops produced elaborate silver plates and pouring ewers in raised gilded detail. Contacts across Eurasia carried those artistic forms eastward. Art historian Toh Sugimura observes that Persian influence reached a high point in China during the Tang period.

Yet Tang silversmiths rarely copied western models unchanged. Curatorial records identify this cup as Chinese work, pairing an Iranian silhouette with Tang floral ornament. It was neither purely Persian nor Chinese. It was something new where traditions met.
```

### Track B — Từ nửa sau `B08` qua `SEQ-03` tới hết Cao trào `B19` (Sau Khoảng lặng 1 `1.5 s` · Trước Khoảng lặng 2 `2.0 s` · `652` từ)

```text
Metal cups were only one layer of the exchange. Across the same Tang court culture, music reveals a deeper connection.

This thirty-two-centimeter clay figure comes from a mid-eighth-century tomb in northern China. Seated on a round stool in a high-waisted robe, she balances a curved harp across one knee. Unlike later European harps, her open L-shaped frame lacks any front pillar closing its outer edge. Scholars classify it as an angular harp, a form repeatedly depicted in Tang court ensembles.

She was not an isolated figure. At New York's Metropolitan Museum, four late seventh-century tomb musicians perform together in clay. One plucks the same open-framed harp right beside companions carrying a pear-shaped lute and wooden clappers. Earlier sixth- and seventh-century figurines show how familiar such ensembles had become in China.

To trace that instrument's deeper ancestry, music historian Bo Lawergren looks west toward Iran. Angular harps had existed there for nearly two millennia before related forms appeared in Tang art. Around six hundred CE, royal reliefs at Taq-e Bostan portrayed musicians playing tall upright harps aboard ceremonial boats. Each slender frame fixed at two points beneath the soundbox via a long tailpiece for roughly twenty-one strings.

Music, however, did not travel alone. Those same networks carried goods and ideas across Eurasia, jumping here to a glazed two-humped camel nearly eighty centimeters high. Though Cleveland's catalog leaves its written text blank, a camel figure in New York fills that gap. Bundled silk cargo across its back echoes the caravans connecting oasis towns with China's great cities.

Beside it stands a seventy-seven-centimeter horse finished in green, amber, and ivory glazes. Museum curators identify the style as sancai, the celebrated three-color ceramic associated with elite Tang burials. Tomb figures supplied transport for the afterlife. Nearby statues of foreign riders reveal how Tang artists pictured travelers arriving from the west.

Those western travelers were not imaginary. Archaeologists have recovered silver coins from twelve Sasanian kings running east from Xinjiang into Chang'an and Luoyang. The most important middlemen were merchants from Sogdiana, an Iranian-speaking crossroads region in Central Asia. Chinese records called them Hu merchants, building trading networks from desert oases to river ports like Yangzhou.

The story shifted again after the Sasanian Empire fell in six fifty-one. Surviving royal son Peroz sought refuge at the Tang court in Chang'an. Historian Edwin Pulleyblank documents a remarkable fascination with Iranian fashions, cuisine, and music across eighth-century Chang'an. At roughly the same moment, historian Toh Sugimura argues, western artistic influence reached one of its high points.

The sea did not stop those influences from traveling farther. Between six thirty and eight thirty-eight, Japanese missions known as Kentoshi repeatedly crossed the East China Sea toward Chang'an. Returning envoys carried Buddhist texts, urban plans, court music, and craft traditions back to Japan. Historians trace a long relay: from Iranian and Sogdian networks, through Tang workshops and Korean artists, into Nara.

In Nara, those influences left physical traces. More than two hundred early gigaku masks survive in Japanese temples and museum collections today. Many were produced for the Great Buddha ceremony at Todai-ji in seven fifty-two. Enlarged eyeholes and stitched rim holes show that performers wore them repeatedly during public temple festivals.

Four years later, another act of preservation changed the fate of these traditions. Forty-nine days after Emperor Shomu died in seven fifty-six, Empress Komyo dedicated hundreds of treasures to Todai-ji. The collection entered an elevated storehouse called the Shoso-in. Among its glassware, lacquerware, and instruments were wooden angular harps known in Japan as kugo.

There the story delivers its final reversal. Bo Lawergren's global survey of ancient harps highlights a striking fact. Across modern Iran, no physical ancient angular harp survives today. Yet eighth-century kugo harps in Nara preserve the two-point brace and long tailpiece carved at Taq-e Bostan. While the empire that inspired the harp fell and adopting courts vanished, the instrument endured—not where it began, but in Japan.
```

### Track C — Sau Khoảng lặng 2 `2.0 s` (`B20` – `B23`, kết thúc trước `3.5 s` thẻ `FX-21` im lặng · `165` từ)

```text
Yet cultural exchange never moved in only one direction. By the ninth century, Chinese white porcelain reached markets in Iraq and Iran, where potters answered with white-glazed ceramics of their own.

Museums also have to live with uncertainty. No surviving record names the Nara mask's carver, no document names the Tang silversmith, and temple performers left no written identities. Evidence preserves the objects, not every person behind them. Surviving sources cannot always separate what came straight from Iran from what Tang workshops reshaped long before reaching Japan.

A museum label tells you where an object was made, found, or preserved, not every influence carried inside its shape. A Persian-inspired cup made in Tang China, an angular harp preserved in Japan, a Persian role danced at Nara. Cultures rarely borrow entire worlds. More often they borrow a form, a melody, or an idea, and quietly make it theirs.

Around where you live, what everyday object, instrument, or custom carries a distant journey from somewhere far away?
```
