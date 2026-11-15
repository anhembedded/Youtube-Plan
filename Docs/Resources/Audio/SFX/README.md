# Thư viện Tiếng động Dùng chung Cấp Dự án (`SFX-01` đến `SFX-33`)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.4 (2026-11-15): thêm `SFX-09` đến `SFX-33` cho AMN-13 (chiến tranh trên biển, radar, phòng họp, văn phòng; do owner tạo bằng ElevenLabs theo prompt ở Storyboard-0.3 mục 5.3, D-100) · 1.3 (2026-11-11): Bổ sung `SFX-08` (`'bowl'`, chuông xoay Mật tông / chuông đồng thiền trầm ngân sâu cho hiện vật Phật giáo) · 1.2 (2026-11-11): `SFX-07` · 1.1 (2026-11-11): `SFX-06` · 1.0 (2026-11-07) |
| Trạng thái | **Chính thức (Official)** — Dùng chung cho mọi ngách (AMN-8, AMN-4, AMN-5, AMN-6, AMN-9,...) |
| Thư mục lưu file | `Docs/Resources/Audio/SFX/` |
| Công cụ sử dụng | `.agents/skills/produce-video/scripts/render_lib.py` (`R.sound(kind, t, dur, db)`) |
| Quyết định phê duyệt | [D-039](../../../Decisions/D-039_sound-effects-synthesised.md), [D-006](../../../Decisions/D-006_use-elevenlabs-starter-for-pilot.md) |

## At a glance
| | |
| :--- | :--- |
| Mục đích | Cung cấp kho hiệu ứng âm thanh (SFX) chất lượng cao, ấm, chuẩn phong cách phim tài liệu, tạo một lần từ ElevenLabs Sound Effects và dùng chung cho mọi ngách trong dự án nhằm tiết kiệm thời gian và chi phí bản quyền |
| Quy tắc âm lượng | Chuẩn hóa biên độ tự động theo độ lớn giọng đọc (RMS) của từng video để luôn nằm dưới lời dẫn: `whoosh` (`-19 dB`), `chime` (`-20 dB`), `sea` (`-27 dB`), `tick` (`-22 dB`), `card` (`-16 dB`), `ceramic` (`-18 dB`), `linger` (`-16 dB`), `bowl` (`-22 dB`) |
| Định dạng kỹ thuật | Mono, 48 kHz, MP3/WAV, chuẩn âm thanh sạch, không chứa tạp âm điện tử hoặc rít tần số cao |

---

## 1. Sổ Đăng ký Chỉ mục Tiếng động (`SFX-01` đến `SFX-33`)

Mọi video trong bất kỳ ngách nào khi cần gọi hiệu ứng âm thanh đều sử dụng chung mã ID và khóa gọi (`kind`) tại bảng này:

| Mã ID | Khóa trong code (`kind`) | Tên file vật lý | Mức âm chuẩn | Mô tả công dụng & Tình huống sử dụng |
| :--- | :--- | :--- | :--- | :--- |
| **`SFX-01`** | `'whoosh'` | `SFX-01_whoosh-soft.mp3` | **`-19 dB`** | **Chuyển động máy quay:** Cú lia nhanh, phóng cận (`zoom-in`), hoặc chuyển cảnh trôi êm theo đường thẳng (`R.move()`). Nghe êm như luồng gió nhẹ lướt qua vải/giấy trong phòng bảo tàng yên tĩnh. |
| **`SFX-02`** | `'chime'` | `SFX-02_chime-spotlight.mp3` | **`-20 dB`** | **Điểm nhấn phát hiện (Aha moment):** Đặt ở nhịp ngắt 0.4s trước khi rọi sáng (`R.spot`) vào một chi tiết quan trọng. Tiếng chuông đồng cổ hoặc marimba một nốt ngân trầm, không chói. |
| **`SFX-03`** | `'sea'` | `SFX-03_sea-waves.mp3` | **`-27 dB`** | **Âm nền môi trường (Atmosphere):** Tiếng sóng biển êm đềm vỗ vào mạn thuyền gỗ cổ; dùng làm nền dưới các cảnh hàng hải, bến cảng, hành trình viễn dương. |
| **`SFX-04`** | `'tick'` | `SFX-04_tick-card.mp3` | **`-22 dB`** | **Chuyển đổi đồ họa / Thẻ thông tin:** Tiếng chạm nhẹ của thẻ gỗ hoặc lật trang giấy tài liệu khi xuất hiện thẻ năm, thẻ chữ tiêu đề hoặc chuyển bố cục. |
| **`SFX-05`** | `'card'` | `SFX-05_card-close.mp3` | **`-16 dB`** | **Đóng video / Thẻ hiện vật:** Hợp âm piano hoặc cello trầm ấm khi mở thẻ thông tin hiện vật cuối video (`Object Card`), tạo cảm giác trang trọng và trọn vẹn. |
| **`SFX-06`** | `'ceramic'` | `SFX-06_ceramic-resonance.mp3` | **`-18 dB`** | **Chạm chất liệu gốm / hiện vật vật lý (Đã có):** Một tiếng gõ tay cực khẽ, trầm ấm lên thân bình gốm sành men (không leng keng gắt), dùng khi soi chi tiết cốt đất, men gốm hoặc cắt sang hiện vật đối chứng. |
| **`SFX-07`** | `'linger'` | `SFX-07_wistful-linger.mp3` | **`-16 dB`** | **Âm kết hồi tưởng, dang dở (Đã có, tiêu chí chung cuối mọi video AMN-8):** Âm vang mong lung, tiếc nuối quá khứ, kết lơ lửng không giải về âm chủ, trải dưới `4 giây` thẻ hiện vật cuối để đọng dư âm. |
| **`SFX-08`** | `'bowl'` / `'singing_bowl'` | `SFX-08_singing-bowl.mp3` | **`-22 dB`** | **Hiện vật Phật giáo / Thiền định / Mật tông (Đã có):** Tiếng chuông xoay đồng Tây Tạng (Tibetan singing bowl) gõ đơn, ngân sâu trầm ấm với dải sóng điều biến chậm 2,2 Hz, ngân dài 3,5 giây tan dần vào tĩnh lặng. Dùng khi ngắm tượng Phật ngồi thiền, rọi sáng tán lá Bồ đề hoặc mở ra cõi Báo thân Mật tông. |
| **`SFX-09`** | `'night_sea'` | `SFX-09_night-sea.mp3` | **`-27 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** nền biển đêm có tàu máy chạy nhanh (AMN-13 SC-1, SC-2); bản thứ hai (nếu có) là `SFX-09_night-sea_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-10`** | `'river_harbor'` | `SFX-10_river-harbor.mp3` | **`-28 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** nền cảng sông buổi sáng (AMN-13 SC-1, SC-5); bản thứ hai (nếu có) là `SFX-10_river-harbor_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-11`** | `'radar_hum'` | `SFX-11_radar-hum.mp3` | **`-30 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** nền phòng chiến đấu tàu, radar quét thưa (SC-3); bản thứ hai (nếu có) là `SFX-11_radar-hum_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-12`** | `'hit_low'` | `SFX-12_hit-low.mp3` | **`-22 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** một cú trầm đơn, không nổ (SC-2, SC-5, SC-6); bản thứ hai (nếu có) là `SFX-12_hit-low_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-13`** | `'gun_far'` | `SFX-13_gun-far.mp3` | **`-26 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** một tiếng pháo hạm xa (SC-2; mỗi lần một tiếng, không nổ trúng đích); bản thứ hai (nếu có) là `SFX-13_gun-far_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-14`** | `'plane_pass'` | `SFX-14_plane-pass.mp3` | **`-28 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** máy bay bay ngang xa (SC-2, SC-5); bản thứ hai (nếu có) là `SFX-14_plane-pass_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-15`** | `'night_storm'` | `SFX-15_night-storm.mp3` | **`-30 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** nền biển đêm có giông xa (SC-3); bản thứ hai (nếu có) là `SFX-15_night-storm_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-16`** | `'sonar_ping'` | `SFX-16_sonar-ping.mp3` | **`-30 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** một tiếng ping sonar (SC-3); bản thứ hai (nếu có) là `SFX-16_sonar-ping_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-17`** | `'radio_static'` | `SFX-17_radio-static.mp3` | **`-30 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** nhiễu vô tuyến sóng ngắn (SC-4); bản thứ hai (nếu có) là `SFX-17_radio-static_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-18`** | `'room_murmur'` | `SFX-18_room-murmur.mp3` | **`-30 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** tiếng phòng họp báo xa (SC-4, SC-5); bản thứ hai (nếu có) là `SFX-18_room-murmur_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-19`** | `'blast_far'` | `SFX-19_blast-far.mp3` | **`-24 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** một tiếng nổ rốc-két gần bến, ngắn (SC-5, một lần); bản thứ hai (nếu có) là `SFX-19_blast-far_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-20`** | `'bow_spray'` | `SFX-20_bow-spray.mp3` | **`-24 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** nước biển tung qua boong (SC-1); bản thứ hai (nếu có) là `SFX-20_bow-spray_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-21`** | `'hull_creak'` | `SFX-21_hull-creak.mp3` | **`-30 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** kẽo kẹt thân tàu (SC-1, SC-2); bản thứ hai (nếu có) là `SFX-21_hull-creak_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-22`** | `'boat_fast_pass'` | `SFX-22_boat-fast-pass.mp3` | **`-26 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** tàu phóng lôi lướt qua (SC-1, SC-2); bản thứ hai (nếu có) là `SFX-22_boat-fast-pass_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-23`** | `'torpedo_launch'` | `SFX-23_torpedo-launch.mp3` | **`-24 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** ngư lôi rời ống phóng, không nổ (SC-2, ba lần); bản thứ hai (nếu có) là `SFX-23_torpedo-launch_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-24`** | `'wind_deck'` | `SFX-24_wind-deck.mp3` | **`-32 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** gió biển trên boong (SC-3, SC-6); bản thứ hai (nếu có) là `SFX-24_wind-deck_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-25`** | `'room_tone_quiet'` | `SFX-25_room-tone-quiet.mp3` | **`-38 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** nền im lặng tự nhiên cho các chỗ lặng; bản thứ hai (nếu có) là `SFX-25_room-tone-quiet_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-26`** | `'carrier_engines_far'` | `SFX-26_carrier-engines-far.mp3` | **`-30 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** động cơ máy bay khởi động xa (SC-4 cuối); bản thứ hai (nếu có) là `SFX-26_carrier-engines-far_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-27`** | `'teleprinter'` | `SFX-27_teleprinter.mp3` | **`-26 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** máy điện báo (SC-3, SC-4); bản thứ hai (nếu có) là `SFX-27_teleprinter_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-28`** | `'paper_rustle'` | `SFX-28_paper-rustle.mp3` | **`-26 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** giấy tờ sột soạt (SC-2, SC-4, SC-5); bản thứ hai (nếu có) là `SFX-28_paper-rustle_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-29`** | `'pen_scratch'` | `SFX-29_pen-scratch.mp3` | **`-28 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** bút máy ký tên (SC-5); bản thứ hai (nếu có) là `SFX-29_pen-scratch_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-30`** | `'key_tap'` | `SFX-30_key-tap.mp3` | **`-24 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** một phím máy chữ khi hiện thẻ chữ; bản thứ hai (nếu có) là `SFX-30_key-tap_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-31`** | `'film_projector'` | `SFX-31_film-projector.mp3` | **`-32 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** máy chiếu phim 16 mm lót dưới clip phim (SC-4, SC-5); bản thứ hai (nếu có) là `SFX-31_film-projector_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-32`** | `'clock_tick_slow'` | `SFX-32_clock-tick-slow.mp3` | **`-32 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** đồng hồ treo tường tích tắc chậm (SC-3 cuối); bản thứ hai (nếu có) là `SFX-32_clock-tick-slow_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |
| **`SFX-33`** | `'whoosh_dark'` | `SFX-33_whoosh-dark.mp3` | **`-20 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** quét hai phía, trầm tối (SC-1, SC-2); bản thứ hai (nếu có) là `SFX-33_whoosh-dark_take2.mp3`. Prompt: [Storyboard-0.3 mục 5.3](../../../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md) |

---

## 2. Thông số & Prompt Mẫu để Tạo Thêm từ ElevenLabs Sound Effects

Khi cần bổ sung hoặc tạo lại âm thanh, truy cập **ElevenLabs $\rightarrow$ Sound Effects**, copy nguyên văn prompt và đặt thời lượng:

| Mã ID | Thời lượng (Duration) | Prompt tiếng Anh chuẩn (Copy & Paste) | Lưu ý thẩm mỹ khi chọn bản |
| :--- | :--- | :--- | :--- |
| **`SFX-01`** | **2.0 s** | `Soft, warm, low-pitched cinematic air whoosh transition, gentle felt camera movement in a quiet museum room, subtle and smooth, no harsh high frequencies or metallic hiss` | Chọn bản trầm ấm, không có tiếng rít kim loại hay tiếng xì trắng |
| **`SFX-02`** | **2.5 s** | `Single soft warm antique bronze bell or gentle wooden marimba harmonic note, quiet documentary discovery accent, warm resonance with natural decay, not bright or electronic` | Chọn bản chỉ có **đúng 1 nốt đơn** ngân tự nhiên rồi tắt, không chọn chuỗi nốt |
| **`SFX-03`** | **12.0 s** | `Gentle calm ocean waves lapping softly against an old wooden sailing ship hull, distant and peaceful maritime ambience, smooth continuous loopable texture, no seagulls or storm` | Chọn bản tiếng sóng vỗ đều, không có tiếng chim hải âu kêu to hay bão gió |
| **`SFX-04`** | **0.5 s** | `Single subtle soft wooden page tap or quiet museum display card click, warm tactile UI transition sound, very short and clean, no metallic snap` | Chọn tiếng gõ gỗ/giấy cực ngắn, dứt khoát và ấm |
| **`SFX-05`** | **3.0 s** | `Soft, deep, warm resonant low piano felt chord or subtle cello harmonic swell for a calm documentary ending card, gentle fade out` | Chọn hợp âm trầm ngân sâu, phai dần êm ái |
| **`SFX-06`** | **1.2 s** | `Single gentle knuckle tap on a glazed antique stoneware ceramic jar in a quiet museum room, warm muted hollow porcelain resonance with natural soft decay, subtle tactile acoustic sound, no sharp metallic clink or echo` | Chọn bản chỉ có **1 tiếng gõ cực khẽ, trầm ấm**, nghe rõ chất gốm sành thật chứ không chói như ly thủy tinh |
| **`SFX-07`** | **4.0 s** | `Wistful, bittersweet unresolved felt piano note and faint distant bowed cello harmonic, melancholic nostalgic museum atmosphere, gentle lingering reverb trailing off into silence as if a memory remains unfinished, subtle acoustic texture, no full resolution or melody` | Chọn bản chỉ có **1–2 âm mộc mong lung, trầm lắng, ngân và lịm dần trong 4 giây với quãng mở dang dở** (không khép tròn như kết thúc trọn vẹn, không có nhạc cụ gõ hay tiếng điện tử) |
| **`SFX-08`** | **3.5 s** | `Single deep warm Tibetan singing bowl strike with long meditative harmonic resonance in a quiet temple room, peaceful spiritual Buddhist ambient tone, slow smooth natural decay into silence, warm acoustic bronze, no harsh mallet click, no electronic distortion` | Chọn bản chỉ có **1 tiếng gõ chuông xoay bằng vồ nỉ êm**, âm ngân trầm sâu (~216 Hz) rung đều đặn, không có tạp âm gõ đanh chói |

---

## 3. Hướng dẫn Kỹ thuật cho Script Dựng (`render_lib.py`)

1. **Vị trí tìm kiếm mặc định:** `render_lib.py` kiểm tra theo thứ tự:
   - Thư mục dùng chung toàn dự án: `Docs/Resources/Audio/SFX/`
   - Thư mục riêng của kênh (nếu có): `Docs/Niches/<niche>/Channel/SFX/`
2. **Cơ chế tải và hòa trộn (`mix_sfx`):**
   - Tự động nạp file `.mp3` hoặc `.wav`, chuyển đổi về 48 kHz mono.
   - Đo lường RMS của giọng dẫn chuyện để căn chỉnh tỉ lệ âm thanh chuẩn xác theo bảng `SFX_DB`.
   - Nếu thiếu file, tự động kích hoạt hàm tạo âm tổng hợp (`_synth`) dự phòng và in cảnh báo nhắc nhở.

