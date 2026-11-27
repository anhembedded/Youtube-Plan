# 05b — Chỉ dẫn Sản xuất Giọng đọc (Voice Production · Bản dài 16:9 Tiếng Anh · Rev 3)

<!-- SCHEMA: VOICE_PRODUCTION_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANGUAGE, VOICE_ACTOR, TTS_MODEL, DATE, STATUS -->
- **Video:** How Persian Art Reached Ancient China and Japan (`silk-road-persia-tang-nara-2026`)
- **Định dạng:** Bản dài 16:9 (`8:11` = `491 s`)
- **Ngôn ngữ:** Tiếng Anh (`en`, `International-EN`)
- **Giọng đọc chuẩn kênh (`[D-025]`):** **Nichalia Schwartz** (`ElevenLabs Voice ID` theo cấu hình `AMN-8/pack.json`)
- **Mô hình TTS (`[D-025]` · `[SRC-153]`):** **Eleven v4 (`eleven_v4`)** — *Cấm thẻ SSML `<break>` hoặc thẻ đếm giây tự chế `[pause x.xs]` trong văn bản TTS*
- **Ngày lập:** 2026-11-26 *(Đồng bộ 1:1 `05_SCRIPT.md` Rev 3 `VD-06` ngày `2026-11-27`)*
- **Cổng chất lượng:** `QG-5` (đồng hành cùng `05_SCRIPT.md`)
- **Trạng thái:** 🟢 Pass (QG-5) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Bản sắc Diễn xuất & Thông số Giọng AI (`Persona, Tone & Eleven v4 Settings`)

- **Hình tượng giọng kể (`CH-8`, `D-034`, `D-118`):** Một giám tuyển hoặc sử gia điềm tĩnh đang đứng cạnh người xem tại bảo tàng — chính xác, sắc gọn, tôn trọng ranh giới bằng chứng và biết dừng đúng lúc khi vật chứng tự đối thoại. Không đọc như bài giảng học thuật đều đều, không lên gân trailer.
- **Tỷ lệ năng lượng cảm xúc:**
  - *`80%` Trò chuyện quan sát vật lý (`SEQ-01`–`SEQ-03`, `B16`–`B18`, `B20`–`B23`):* Nhịp khóa **`138 WPM`** (`2.30` từ/giây), âm vực trung-trầm gần micro, nhấn rõ động từ hành động và địa danh phân biệt (*Persia, today's Iran*, *Chinese work*, *Sasanian silhouette*, *circular plinth*).
  - *`20%` Lắng đọng nhận thức (`B08` cuối đoạn chén bạc & `B19` cao trào đàn hạc *kugo*):* Hạ nhẹ tốc độ xuống `~132–135 WPM`, ngắt gọn sau *"never physically survived"* trước khi ngân ở *"Carved Iranian rock echoes inside surviving wooden instruments from Japan."*
- **Thiết lập tham chiếu Eleven v4 (`AMN-8`):**
  - `Stability`: `0.55`
  - `Similarity Boost`: `0.78`
  - `Style`: `0.15`
  - `Speed`: `0.97` – `0.99` (mục tiêu `138` WPM)

---

## 2. Từ điển Phát âm Chuẩn hóa — `100%` Danh từ riêng & Thuật ngữ (`Pronunciation Lexicon`)

| Từ / Cụm từ trong Kịch bản | Nguồn gốc | Phiên âm IPA chuẩn (`/…/`) | Gợi ý nhấn trọng âm cho Kiểm thính (`Layer 7–8`) |
| :--- | :---: | :---: | :--- |
| **Nara** | Nhật Bản | `/ˈnɑːrə/` | Âm `ah` mở, trọng âm đầu (`NAH-ruh`). |
| **Gigaku** | Nhật Bản | `/ˈɡiːɡɑːkuː/` | `g` cứng như *go* (`GEE-gah-koo`). |
| **Nihon shoki** | Nhật Bản | `/niːˈhoʊn ˈʃoʊki/` | `nee-HOHN SHOH-kee`. |
| **Mimashi** | Triều Tiên / Nhật | `/miˈmɑːʃi/` | `mee-MAH-shee`. |
| **Baekje** | Triều Tiên cổ | `/ˈbɛktʃeɪ/` | `BEK-cheh` (vương quốc cổ trên bán đảo Triều Tiên). |
| **Todai-ji** (`Tōdai-ji`) | Nhật Bản | `/ˈtoʊdaɪdʒiː/` | `TOH-dye-jee`. |
| **Shomu** (`Shōmu`) | Nhật Bản | `/ˈʃoʊmuː/` | `SHOH-moo`. |
| **Komyo** (`Kōmyō`) | Nhật Bản | `/ˈkoʊmjoʊ/` | `KOH-myoh`. |
| **Shoso-in** (`Shōsō-in`) | Nhật Bản | `/ˈʃoʊsoʊ.iːn/` | Ngắt nhẹ trước *in* (`SHOH-soh-een`). |
| **Kentoshi** (`Kentōshi`) | Nhật Bản | `/kɛnˈtoʊʃi/` | `ken-TOH-shee`. |
| **Kugo** | Nhật Bản | `/ˈkuːɡoʊ/` | `KOO-goh`. |
| **Sasanian** | Ba Tư cổ | `/səˈseɪniən/` | `suh-SAY-nee-uhn`. |
| **Taq-e Bostan** (`Ṭāq-e Bostān`) | Ba Tư cổ | `/tɑːk eɪ bɒsˈtɑːn/` | `TAHK-eh bos-TAHN`. |
| **Peroz** (`Pērōz`) | Ba Tư cổ | `/piːˈroʊz/` | `pee-ROHZ`. |
| **Sogdians** | Trung Á | `/ˈsɒɡdiənz/` | `SOG-dee-uhnz`. |
| **Chang'an** | Trung Quốc | `/tʃɑːŋˈɑːn/` | `chahng-AHN`. |
| **Luoyang** | Trung Quốc | `/lwɔːˈjɑːŋ/` | `lwoh-YAHNG`. |
| **Xinjiang** | Trung Quốc | `/ʃɪnˈdʒjɑːŋ/` | `shin-JYAHNG`. |
| **Dunhuang** | Trung Quốc | `/dʊnˈhwɑːŋ/` | `doon-HWAHNG`. |
| **Sancai** | Trung Quốc | `/ˈsɑːntsaɪ/` | `SAHN-tsye`. |
| **JAANUS** | Học thuật | `/ˈdʒɑːnəs/` | `JAH-nuhs`. |
| **Bo Lawergren** | Học giả | `/boʊ ˈlɑːvərɡrɛn/` | `boh LAH-ver-gren`. |
| **Toh Sugimura** | Học giả | `/toʊ suːɡiˈmʊərə/` | `toh soo-gee-MOO-rah`. |

---

## 3. Quy ước Ngắt nhịp & Ghi chú `video-retime` tách riêng khỏi TTS (`[SRC-153]`)

| Mã Khoảng lặng / Ranh giới | Vị trí Sau Câu | Thời lượng Im lặng (`Room Tone -36 dB`) | Mục đích & Tác vụ `video-retime` |
| :--- | :---: | :---: | :--- |
| **Khoảng lặng 1** | Cuối phần đầu `B08` (`"...only part of this exchange."`) | **`1.5 s`** | Chèn `1.5 s` giữ Room Tone `-36 dB` giữa Track A và Track B bằng `video-retime` để mắt soi cận hoa văn chạm bạc trên `VA-02` trước câu chuyển sang dàn nhạc. |
| **Khoảng lặng 2** | Cuối cao trào `B19` (`"...surviving wooden instruments from Japan."`) | **`2.0 s`** | Chèn `2.0 s` giữ Room Tone `-36 dB` giữa Track B và Track C ngay sau phát hiện Bo Lawergren trước khi `B20` mở mạch đối chiều gốm TK 9. |
| **Thẻ Kết Im lặng `FX-21`** | Cuối `B23` (`"...which connection surprised you most?"` → hết video) | **`3.5 s`** | **Không VO, không SFX (`D-156`)**: kết thúc Track C trước `3.5 s` cuối cùng của video (`8:07.5–8:11.0`) trên thẻ `FX-21`, vùng phải chừa sẵn cho YouTube End-Screen suốt `15 s` cuối (`7:56–8:11`). |

---

## 4. Văn bản Thu âm Sạch Gửi Eleven v4 (Pure TTS Blocks — Khớp 1:1 với `05_SCRIPT.md` Rev 3, `1061` từ)

### Track A — `SEQ-01` & `SEQ-02` đến trước Khoảng lặng 1 (`1.5 s` · `342` từ)

```text
Workers in Japan carved this wooden mask thirteen centuries ago. Its role depicts a boy from Persia, today's Iran. The Persian boy was a stage character. Japanese workshops carved the wood locally. Why did a Japanese rite cast him?

Set a Chinese silver cup beside it. One shows a foreign role; the other echoes an Iranian shape. Distinct routes brought both East.

Inside, this mask was no flat ornament. Carvers hollowed paulownia wood into a twenty-eight-centimeter helmet. Small slits let actors see and breathe. It belonged to gigaku, a form of masked theater performed at Buddhist temples. Museum archives note some surviving gigaku masks were nearly four times larger than a human head.

An eighth-century court chronicle, the Nihon shoki, records how gigaku arrived. In six twelve, a dancer named Mimashi sailed from Baekje in Korea after studying in southern China. Historical accounts suggest masked players combined processions and short theatrical scenes with music. Flutes, gongs, and waist-drums set stage tempo.

Art historians at JAANUS observe that exaggerated noses and deep-set eyes on many masks recall Persian or Indian faces. Those stylized features suggest possible Central Asian artistic roots. Scripts vanished, and makers stay unrecorded here. To examine tangible shapes in metal and clay, our trail crosses to Chang'an.

In Tang China, scale narrows from giant wooden helmets to nine centimeters of silver. Crafted early in the eighth century, this stem cup resembles a small gilded goblet. Elites used it for tea or wine. Cleveland curators note that stem cups had been a popular vessel shape in Persia's Sasanian Empire.

Museums in Cleveland and New York preserve earlier Iranian silver bowls. Between four hundred and six hundred, Sasanian workshops crafted ornate hunting plates and pouring ewers in raised gold. Trade networks carried those vessel styles east. Art historian Toh Sugimura observes that Iranian artistic influence in China peaked under Tang rule.

Tang silversmiths, however, adapted Iranian models locally. Museum records identify this cup as Chinese work blending a Sasanian silhouette with fine chased decoration. Metal cups reveal only part of this exchange.
```

### Track B — Từ nửa sau `B08` qua `SEQ-03` tới hết Cao trào `B19` (Sau Khoảng lặng 1 `1.5 s` · Trước Khoảng lặng 2 `2.0 s` · `574` từ)

```text
Tang palace music figurines preserve an even closer match in painted clay.

This thirty-two-centimeter ceramic figure belongs to tomb sculptures made in northern China during the mid-700s. She rests cleanly on a circular plinth. Wearing a high-waisted gown, she balances a curved harp upright across her right knee and lap. Her open L-shaped frame lacks any front pillar. Curators classify it as an angular harp played in Tang courts.

She does not sit in isolation. New York's Metropolitan Museum keeps four late seventh-century musicians performing as one group. One plucks that same open-framed harp beside companions carrying a pear-shaped lute and wooden clappers. Earlier sixth- and seventh-century pieces show how common those court ensembles had become across China.

Bo Lawergren traces this design to Iran. Angular harps had existed there since nineteen hundred BCE. Around six hundred CE, royal stone reliefs at Taq-e Bostan carved musicians playing upright harps inside hunting boats. Each slender frame hangs from a long tailpiece locked at two distinct points. In Lawergren’s broader survey, upright harps like these typically carried fifteen to twenty-five strings, commonly twenty-one.

Other Tang sculptures provide historical context rather than direct proof of Persian artistry by themselves. This tall glazed camel shows trade scale. Cleveland leaves its digital text blank, yet the eighty-centimeter form endures. A companion camel in New York carries packed saddlebags.

Beside the camel stands a seventy-seven-centimeter horse in bright three-color sancai glaze. Sancai tomb statues signaled elite social status. Nearby glazed riders show how Tang artists pictured foreign travelers arriving across Central Asian caravan routes into China.

Silver coins from twelve Sasanian kings trace travel across Xinjiang into Chang'an and Luoyang. The key overland traders were Sogdians from Iranian-speaking Central Asia. Letters near Dunhuang map their trading networks. Later Chinese records trace Sogdian settlements across Tang capitals, while woven Sogdian silk framed archers inside pearl roundels.

These cultural currents moved on separate clocks rather than one march east. Mimashi reached Japan in six twelve, before Tang rule began or Sasanian Persia collapsed in six fifty-one. Iranian fashions surged across eighth-century Tang cities. Royal refugee Peroz fled to Chang'an just as maritime missions reached Japan.

Between six thirty and eight thirty-eight, Japanese envoys called Kentoshi crossed the East China Sea. Returning delegations brought Buddhist texts, city grids, palace music, and craft traditions home. Multiple routes overlapped across land and sea. Surviving records cannot prove which exact path carried any single motif from Iran to Japanese temples.

In Nara, surviving wooden masks preserve glimpses of that festival world. More than two hundred early gigaku masks endure across Japanese collections today. Many reside inside Nara’s imperial Shoso-in treasury. Widened eyeholes and cloth-cap stitch marks on masks made for seven fifty-two ceremonies record repeated public performances.

Four years later, another imperial act shaped preservation at Todai-ji. In seven fifty-six, Empress Komyo dedicated roughly six hundred fifty treasures of Emperor Shomu to the temple. Those gifts entered the elevated Shoso-in. The repository later preserved artifacts from across Asia, including rare wooden angular harps known in Japan as kugo.

Bo Lawergren's global harp survey brings those distant worlds cleanly into focus. Angular harps endured in Persia until the seventeenth century. Yet early Sasanian examples never physically survived. Modern scholars study their structure only from stone reliefs carved at Taq-e Bostan. Remarkably, eighth-century Japanese kugo preserve that slender tailpiece and two-point brace inside wooden instruments kept at Nara. Carved Iranian rock echoes inside surviving wooden instruments from Japan.
```

### Track C — Sau Khoảng lặng 2 `2.0 s` (`B20` – `B23`, kết thúc trước `3.5 s` thẻ `FX-21` im lặng · `145` từ)

```text
The exchange also moved in the opposite direction. By the ninth century, fine Chinese white porcelain sailed westward across sea lanes to Iraq and Iran. Local potters answered with bright white tin-glazed ceramic dishes inspired by Chinese wares.

Clear evidentiary gaps remain in the record. The museum files we consulted do not identify who crafted these five Cleveland objects. Nor do surviving accounts explain how many intermediate hands reshaped each pattern before it entered a Japanese workshop.

A museum country label records where an object was finished, not every tradition woven inside it. Chinese silver holds an Iranian vessel silhouette, while Japanese wood preserves a Persian stage character. Craft forms crossed empires without crossing swords.

Across deserts, courts, and open sea, shared designs adapted quietly across countless distant workshops. Between the Nara mask, the silver cup, and the angular harp, which connection surprised you most?
```
