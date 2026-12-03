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
  - *`20%` Lắng đọng nhận thức (`B08` cuối đoạn chén bạc & `B19` cao trào đàn hạc *kugo*):* Hạ nhẹ tốc độ xuống `~132–135 WPM`, ngắt gọn sau *"the lower rod at two points"* trước khi ngân ở *"A design recorded in Iranian stone can still be recognized in Japanese wood."*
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
| **Taikōji** | Nhật Bản | `/taɪˈkoʊdʒiː/` | `tye-KOH-jee` (vai cậu bé Ba Tư trong *gigaku*, không đọc thành tên chùa). |
| **Bo Lawergren** | Học giả | `/boʊ ˈlɑːvərɡrɛn/` | `boh LAH-ver-gren`. |
| **Toh Sugimura** | Học giả | `/toʊ suːɡiˈmʊərə/` | `toh soo-gee-MOO-rah`. |

---

## 3. Quy ước Ngắt nhịp & Ghi chú `video-retime` tách riêng khỏi TTS (`[SRC-153]`)

| Mã Khoảng lặng / Ranh giới | Vị trí Sau Câu | Thời lượng Im lặng (`Room Tone -36 dB`) | Mục đích & Tác vụ `video-retime` |
| :--- | :---: | :---: | :--- |
| **Khoảng lặng 1** | Cuối phần đầu `B08` (`"...only part of this exchange."`) | **`1.5 s`** | Chèn `1.5 s` giữ Room Tone `-36 dB` giữa Track A và Track B bằng `video-retime` để mắt soi cận hoa văn chạm bạc trên `VA-02` trước câu chuyển sang dàn nhạc. |
| **Khoảng lặng 2** | Cuối cao trào `B19` (`"...still be recognized in Japanese wood."`) | **`2.0 s`** | Chèn `2.0 s` giữ Room Tone `-36 dB` giữa Track B và Track C ngay sau phát hiện Bo Lawergren trước khi `B20` mở mạch đối chiều gốm TK 9. |
| **Thẻ Kết Im lặng `end-card`** | Cuối `B23` (`"...which connection surprised you most?"` → hết video) | **`3.5 s`** | **Không VO, không SFX (`D-156`)**: kết thúc Track C trước `3.5 s` cuối cùng của video (`8:07.5–8:11.0`) trên thẻ `end-card`, vùng phải chừa sẵn cho YouTube End-Screen suốt `15 s` cuối (`7:56–8:11`). |

---

## 4. Văn bản Thu âm Sạch Gửi Eleven v4 (Pure TTS Blocks — Khớp 1:1 với `05_SCRIPT.md` Rev 3 Final Polish, `1015` từ)

### Track A — `SEQ-01` & `SEQ-02` đến trước Khoảng lặng 1 (`1.5 s` · `324` từ)

```text
Japanese carvers hollowed this lacquered wooden mask roughly thirteen centuries ago. Its title names a young boy from Persia, today's Iran. The mask represents a character in Japanese Buddhist theatrical performances. How did Persian artistry reach ancient Japan?

Set a Chinese silver cup beside it. Local workshops crafted both, yet Iranian artistic echoes appear across uncertain Asian routes.

This mask was designed to surround an actor's head. Carvers hollowed solid wood into a twenty-eight-centimeter helmet covering an actor's crown and face. Small slits let actors see and breathe. It belonged to gigaku, an ancient tradition of masked theatrical dance.

An eighth-century chronicle, the Nihon shoki, records how gigaku reached Japan. In six twelve, a dancer named Mimashi arrived from Baekje on the Korean peninsula after studying in southern China. Later accounts suggest troupes paraded behind music before acting short mimes. Flutes, gongs, and waist-drums set stage tempo.

Scholars of Japanese art notice high-bridged noses and deep-set eyes across many surviving gigaku masks. Those features suggest possible Central Asian roots before the theater traveled east. Original scripts vanished long ago. To trace sharper physical parallels, our trail crosses the sea to Chang'an.

In Tang China, scale narrows from giant wooden helmets to nine centimeters of silver. Hammered early in the eighth century, this tiny silver goblet gleams with a gilded interior bowl. Vessels of this type served tea and wine at elite tables. Cleveland curators trace its footed silhouette back to Sasanian Iran.

Museums in Cleveland and New York preserve earlier Iranian silver bowls. Between four hundred and six hundred, Sasanian workshops crafted ornate hunting plates and pouring ewers in raised gold. Trade networks carried those vessel styles east. Art historian Toh Sugimura observes that Iranian artistic influence in China peaked under Tang rule.

Tang silversmiths, however, adapted Iranian models locally. Museum records identify this cup as Chinese work blending a Sasanian silhouette with fine chased decoration. Metal cups reveal only part of this exchange.
```

### Track B — Từ nửa sau `B08` qua `SEQ-03` tới hết Cao trào `B19` (Sau Khoảng lặng 1 `1.5 s` · Trước Khoảng lặng 2 `2.0 s` · `544` từ)

```text
Tang palace music figurines preserve an even closer match in painted clay.

This thirty-two-centimeter ceramic musician comes from northern China in the mid-eighth century. Seated on a round base, she balances a curved harp upright against her shoulder and lap. The soundbox and lower rod meet at an angle, leaving the front of the frame open. Such harps held court prominence.

She was no rare solo curiosity. New York's Metropolitan Museum keeps four late seventh-century musicians performing as one group. One plucks that same pillarless harp beside companions carrying a pear-shaped lute and wooden clappers. Earlier figurines show that these instruments were already part of China's musical world.

Music historian Bo Lawergren traces this particular harp design to ancient Iran. Around six hundred CE, royal stone reliefs at Taq-e Bostan carved musicians playing upright harps inside hunting boats. Below the upright hollow soundbox runs a thin lower rod. A supporting tailpiece drops beneath the box to carry that rod, while a pin locks both parts together. That two-point brace became its signature.

Crafts traveled alongside living caravan traffic. Towering nearly eighty centimeters tall, this Tang camel captures the scale of desert trade. Across Tang cities, imported styles rode in beside foreign merchants and fashions. New York keeps another with packed saddlebags.

Beside the camel stands a seventy-seven-centimeter horse in bright three-color sancai glaze. Three-color tomb statues signaled elite status. Glazed companion riders show how Tang artists pictured travelers arriving across Central Asian caravan routes.

Silver coins from twelve Sasanian kings trace travel across Xinjiang into Chang'an and Luoyang. The key overland traders were Sogdians from Iranian-speaking Central Asia. Letters near Dunhuang map their trading networks. Later Chinese records trace Sogdian settlements across Tang capitals, while woven Sogdian silk framed archers inside pearl roundels.

Decades after Mimashi introduced gigaku to Japan, upheaval struck Persia itself. When the Sasanian Empire fell in six fifty-one, exiled royal heir Peroz sought shelter at the Tang court. By the early eighth century, Iranian dress, music, and metalwork surged across Chang'an. Japan, meanwhile, maintained its own maritime connections with China.

Between six thirty and eight thirty-eight, Japanese envoys called Kentoshi crossed the East China Sea. Returning delegations brought Buddhist texts, city grids, palace music, and craft traditions home. Multiple routes overlapped across land and sea. Surviving records cannot prove which exact path carried any single motif from Iran to Japanese temples.

Over two hundred early gigaku masks endure in Japan. Many belong to Todai-ji, Nara's great Buddhist temple, and its Shoso-in treasury. Masks made for seven fifty-two temple ceremonies bear widened eyeholes and stitched holes from heavy wear. Cleveland's mask belongs to that same Nara world.

Four years later, Empress Komyo placed an extraordinary gift inside that elevated timber storehouse. In seven fifty-six, she dedicated roughly six hundred fifty of Emperor Shomu's possessions to Todai-ji's Great Buddha. Imperial seals guarded the collection for centuries. Alongside royal gifts, Shoso-in preserved rare wooden angular harps called kugo.

In Iran, ancient reliefs record the shape of these instruments. But in Japan, something more tangible survives. Lawergren identified the same distinctive construction in eighth-century harps preserved at Nara: a descending support and a pin securing the lower rod at two points. A design recorded in Iranian stone can still be recognized in Japanese wood.
```

### Track C — Sau Khoảng lặng 2 `2.0 s` (`B20` – `B23`, kết thúc trước `3.5 s` thẻ `FX-21` im lặng · `147` từ)

```text
The exchange also moved in the opposite direction. By the ninth century, fine Chinese white porcelain sailed westward across sea lanes to Iraq and Iran. Local potters answered with bright white tin-glazed ceramic dishes inspired by Chinese wares.

Still, history keeps much in shadow. The names of the craftsmen behind these five objects remain unknown. We cannot trace every workshop or count the hands that reshaped each design before it reached Japan. Only the objects speak.

A museum label marks where an object was finished, not every tradition folded inside. Chinese silver holds an Iranian silhouette. Japanese wood preserves both a Persian theatrical character and traces of an Iranian musical tradition. Empires fell, yet shared designs endured.

Across deserts, courts, and open sea, shared designs adapted quietly across countless distant workshops. Between the Nara mask, the silver cup, and the angular harp, which connection surprised you most?
```
