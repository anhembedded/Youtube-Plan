# Thư viện Tiếng động Dùng chung Cấp Dự án (`SFX-01` đến `SFX-48`)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.8 (2026-11-16): `SFX-48` (hơi thở tiêu điểm) thay `SFX-02` cho hiệu ứng làm tối nền ở AMN-8; hai take owner tạo bằng ElevenLabs · 1.7 (2026-11-15): `SFX-34` đến `SFX-46` đã có file (owner thêm, 37 file gồm các take; đổi tên theo chuẩn; `SFX-47` thêm sau cùng ngày, 3 take) · 1.6 (2026-11-15): đăng ký `SFX-47` (bước chân trên đường đất) cho video cuộn Nam tuần · 1.5 (2026-11-15): đăng ký `SFX-34` đến `SFX-46` cho video cuộn Nam tuần của AMN-8 (chưa tạo; D-107) · 1.4 (2026-11-15): thêm `SFX-09` đến `SFX-33` cho AMN-13 (chiến tranh trên biển, radar, phòng họp, văn phòng; do owner tạo bằng ElevenLabs theo prompt ở Storyboard-0.3 mục 5.3, D-100) · 1.3 (2026-11-11): Bổ sung `SFX-08` (`'bowl'`, chuông xoay Mật tông / chuông đồng thiền trầm ngân sâu cho hiện vật Phật giáo) · 1.2 (2026-11-11): `SFX-07` · 1.1 (2026-11-11): `SFX-06` · 1.0 (2026-11-07) |
| Trạng thái | **Chính thức (Official)** — Dùng chung cho mọi ngách (AMN-8, AMN-4, AMN-5, AMN-6, AMN-9,...) |
| Thư mục lưu file | `Docs/Resources/Audio/SFX/` |
| Công cụ sử dụng | `.agents/skills/produce-video/scripts/render_lib.py` (`R.sound(kind, t, dur, db)`) |
| Quyết định phê duyệt | [D-039](../../../Decisions/D-039_sound-effects-synthesised.md), [D-006](../../../Decisions/D-006_use-elevenlabs-starter-for-pilot.md) |

## At a glance
| | |
| :--- | :--- |
| Mục đích | Cung cấp kho hiệu ứng âm thanh (SFX) chất lượng cao, ấm, chuẩn phong cách phim tài liệu, tạo một lần từ ElevenLabs Sound Effects và dùng chung cho mọi ngách trong dự án nhằm tiết kiệm thời gian và chi phí bản quyền |
| Quy tắc âm lượng | Mọi video cộng thêm `+6 dB` vào các mức dưới đây qua `sfx_gain_db` của `pack.json` ([D-135](../../../Decisions/D-135_all-channels-music-and-sfx-standard-levels.md)). Chuẩn hóa biên độ tự động theo độ lớn giọng đọc (RMS) của từng video để luôn nằm dưới lời dẫn: `whoosh` (`-19 dB`), `chime` (`-20 dB`), `sea` (`-27 dB`), `tick` (`-22 dB`), `card` (`-16 dB`), `ceramic` (`-18 dB`), `linger` (`-16 dB`), `bowl` (`-22 dB`) |
| Định dạng kỹ thuật | Mono, 48 kHz, MP3/WAV, chuẩn âm thanh sạch, không chứa tạp âm điện tử hoặc rít tần số cao |

---

## 1. Sổ Đăng ký Chỉ mục Tiếng động (`SFX-01` đến `SFX-48`)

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
| **`SFX-09`** | `'night_sea'` | `SFX-09_night-sea.mp3` | **`-27 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** nền biển đêm có tàu máy chạy nhanh (AMN-13 SC-1, SC-2); bản thứ hai (nếu có) là `SFX-09_night-sea_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-10`** | `'river_harbor'` | `SFX-10_river-harbor.mp3` | **`-28 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** nền cảng sông buổi sáng (AMN-13 SC-1, SC-5); bản thứ hai (nếu có) là `SFX-10_river-harbor_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-11`** | `'radar_hum'` | `SFX-11_radar-hum.mp3` | **`-30 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** nền phòng chiến đấu tàu, radar quét thưa (SC-3); bản thứ hai (nếu có) là `SFX-11_radar-hum_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-12`** | `'hit_low'` | `SFX-12_hit-low.mp3` | **`-22 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** một cú trầm đơn, không nổ (SC-2, SC-5, SC-6); bản thứ hai (nếu có) là `SFX-12_hit-low_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-13`** | `'gun_far'` | `SFX-13_gun-far.mp3` | **`-26 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** một tiếng pháo hạm xa (SC-2; mỗi lần một tiếng, không nổ trúng đích); bản thứ hai (nếu có) là `SFX-13_gun-far_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-14`** | `'plane_pass'` | `SFX-14_plane-pass.mp3` | **`-28 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** máy bay bay ngang xa (SC-2, SC-5); bản thứ hai (nếu có) là `SFX-14_plane-pass_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-15`** | `'night_storm'` | `SFX-15_night-storm.mp3` | **`-30 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** nền biển đêm có giông xa (SC-3); bản thứ hai (nếu có) là `SFX-15_night-storm_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-16`** | `'sonar_ping'` | `SFX-16_sonar-ping.mp3` | **`-30 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** một tiếng ping sonar (SC-3); bản thứ hai (nếu có) là `SFX-16_sonar-ping_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-17`** | `'radio_static'` | `SFX-17_radio-static.mp3` | **`-30 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** nhiễu vô tuyến sóng ngắn (SC-4); bản thứ hai (nếu có) là `SFX-17_radio-static_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-18`** | `'room_murmur'` | `SFX-18_room-murmur.mp3` | **`-30 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** tiếng phòng họp báo xa (SC-4, SC-5); bản thứ hai (nếu có) là `SFX-18_room-murmur_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-19`** | `'blast_far'` | `SFX-19_blast-far.mp3` | **`-24 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** một tiếng nổ rốc-két gần bến, ngắn (SC-5, một lần); bản thứ hai (nếu có) là `SFX-19_blast-far_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-20`** | `'bow_spray'` | `SFX-20_bow-spray.mp3` | **`-24 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** nước biển tung qua boong (SC-1); bản thứ hai (nếu có) là `SFX-20_bow-spray_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-21`** | `'hull_creak'` | `SFX-21_hull-creak.mp3` | **`-30 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** kẽo kẹt thân tàu (SC-1, SC-2); bản thứ hai (nếu có) là `SFX-21_hull-creak_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-22`** | `'boat_fast_pass'` | `SFX-22_boat-fast-pass.mp3` | **`-26 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** tàu phóng lôi lướt qua (SC-1, SC-2); bản thứ hai (nếu có) là `SFX-22_boat-fast-pass_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-23`** | `'torpedo_launch'` | `SFX-23_torpedo-launch.mp3` | **`-24 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** ngư lôi rời ống phóng, không nổ (SC-2, ba lần); bản thứ hai (nếu có) là `SFX-23_torpedo-launch_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-24`** | `'wind_deck'` | `SFX-24_wind-deck.mp3` | **`-32 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** gió biển trên boong (SC-3, SC-6); bản thứ hai (nếu có) là `SFX-24_wind-deck_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-25`** | `'room_tone_quiet'` | `SFX-25_room-tone-quiet.mp3` | **`-38 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** nền im lặng tự nhiên cho các chỗ lặng; bản thứ hai (nếu có) là `SFX-25_room-tone-quiet_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-26`** | `'carrier_engines_far'` | `SFX-26_carrier-engines-far.mp3` | **`-30 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** động cơ máy bay khởi động xa (SC-4 cuối); bản thứ hai (nếu có) là `SFX-26_carrier-engines-far_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-27`** | `'teleprinter'` | `SFX-27_teleprinter.mp3` | **`-26 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** máy điện báo (SC-3, SC-4); bản thứ hai (nếu có) là `SFX-27_teleprinter_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-28`** | `'paper_rustle'` | `SFX-28_paper-rustle.mp3` | **`-26 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** giấy tờ sột soạt (SC-2, SC-4, SC-5); bản thứ hai (nếu có) là `SFX-28_paper-rustle_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-29`** | `'pen_scratch'` | `SFX-29_pen-scratch.mp3` | **`-28 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** bút máy ký tên (SC-5); bản thứ hai (nếu có) là `SFX-29_pen-scratch_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-30`** | `'key_tap'` | `SFX-30_key-tap.mp3` | **`-24 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** một phím máy chữ khi hiện thẻ chữ; bản thứ hai (nếu có) là `SFX-30_key-tap_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-31`** | `'film_projector'` | `SFX-31_film-projector.mp3` | **`-32 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** máy chiếu phim 16 mm lót dưới clip phim (SC-4, SC-5); bản thứ hai (nếu có) là `SFX-31_film-projector_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-32`** | `'clock_tick_slow'` | `SFX-32_clock-tick-slow.mp3` | **`-32 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** đồng hồ treo tường tích tắc chậm (SC-3 cuối); bản thứ hai (nếu có) là `SFX-32_clock-tick-slow_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-33`** | `'whoosh_dark'` | `SFX-33_whoosh-dark.mp3` | **`-20 dB`** | **AMN-13 (đã có, take 1 chưa nghe chọn):** quét hai phía, trầm tối (SC-1, SC-2); bản thứ hai (nếu có) là `SFX-33_whoosh-dark_take2.mp3`. Prompt: bảng "Prompt tạo SFX-09 đến SFX-33" cuối README này |
| **`SFX-34`** | `'wall_wind'` | `SFX-34_wall-wind.mp3` | **`-30 dB`** | **AMN-8 video cuộn Nam tuần (đã có, owner tạo bằng ElevenLabs; bản chính `SFX-34_wall-wind.mp3`; bản khác: take 2; chưa nghe chọn):** gió trên tường thành (SND-01, 18). Prompt và thời lượng: [Sound-Design §2](../../../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Sound-Design.md) |
| **`SFX-35`** | `'hooves_bridge'` | `SFX-35_hooves-bridge.mp3` | **`-26 dB`** | **AMN-8 video cuộn Nam tuần (đã có, owner tạo bằng ElevenLabs; bản chính `SFX-35_hooves-bridge.mp3`; bản khác: take 2, 4; chưa nghe chọn):** vó ngựa qua cầu đá (SND-03, 18, 30). Prompt và thời lượng: [Sound-Design §2](../../../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Sound-Design.md) |
| **`SFX-36`** | `'crowd_far'` | `SFX-36_crowd-far.mp3` | **`-32 dB`** | **AMN-8 video cuộn Nam tuần (đã có, owner tạo bằng ElevenLabs; bản chính `SFX-36_crowd-far.mp3`; bản khác: take 2, 3, 4; chưa nghe chọn):** đám đông xa, không lời (SND-04, 18, 24). Prompt và thời lượng: [Sound-Design §2](../../../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Sound-Design.md) |
| **`SFX-37`** | `'silk_flutter'` | `SFX-37_silk-flutter.mp3` | **`-28 dB`** | **AMN-8 video cuộn Nam tuần (đã có, owner tạo bằng ElevenLabs; bản chính `SFX-37_silk-flutter.mp3`; bản khác: take 2, 3; chưa nghe chọn):** vải lọng lay (SND-05, 09). Prompt và thời lượng: [Sound-Design §2](../../../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Sound-Design.md) |
| **`SFX-38`** | `'scroll_unroll'` | `SFX-38_scroll-unroll.mp3` | **`-22 dB`** | **AMN-8 video cuộn Nam tuần (đã có, owner tạo bằng ElevenLabs; bản chính `SFX-38_scroll-unroll.mp3`; bản khác: take 4; chưa nghe chọn):** lụa mở dài, gỗ lăn nhẹ (SND-08, 17). Prompt và thời lượng: [Sound-Design §2](../../../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Sound-Design.md) |
| **`SFX-39`** | `'ink_grind'` | `SFX-39_ink-grind.mp3` | **`-28 dB`** | **AMN-8 video cuộn Nam tuần (đã có, owner tạo bằng ElevenLabs; bản chính `SFX-39_ink-grind.mp3`; bản khác: take 2, 3; chưa nghe chọn):** mài mực (SND-09, 27). Prompt và thời lượng: [Sound-Design §2](../../../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Sound-Design.md) |
| **`SFX-40`** | `'brush_silk'` | `SFX-40_brush-silk.mp3` | **`-28 dB`** | **AMN-8 video cuộn Nam tuần (đã có, owner tạo bằng ElevenLabs; bản chính `SFX-40_brush-silk.mp3`; bản khác: take 2, 3; chưa nghe chọn):** bút trên lụa (SND-28). Prompt và thời lượng: [Sound-Design §2](../../../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Sound-Design.md) |
| **`SFX-41`** | `'storeroom_door'` | `SFX-41_storeroom-door.mp3` | **`-24 dB`** | **AMN-8 video cuộn Nam tuần (đã có, owner tạo bằng ElevenLabs; bản chính `SFX-41_storeroom-door.mp3`; bản khác: take 2, 3; chưa nghe chọn):** cửa kho gỗ nặng khép, vang dài (SND-29). Prompt và thời lượng: [Sound-Design §2](../../../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Sound-Design.md) |
| **`SFX-42`** | `'mountain_wind'` | `SFX-42_mountain-wind.mp3` | **`-30 dB`** | **AMN-8 video cuộn Nam tuần (đã có, owner tạo bằng ElevenLabs; bản chính `SFX-42_mountain-wind.mp3`; bản khác: take 2, 4; chưa nghe chọn):** gió núi và thông (SND-21, 22). Prompt và thời lượng: [Sound-Design §2](../../../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Sound-Design.md) |
| **`SFX-43`** | `'bell_far'` | `SFX-43_bell-far.mp3` | **`-26 dB`** | **AMN-8 video cuộn Nam tuần (đã có, owner tạo bằng ElevenLabs; bản chính `SFX-43_bell-far.mp3`; bản khác: take 3; chưa nghe chọn):** một tiếng chuông xa (SND-23). Prompt và thời lượng: [Sound-Design §2](../../../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Sound-Design.md) |
| **`SFX-44`** | `'stream_village'` | `SFX-44_stream-village.mp3` | **`-30 dB`** | **AMN-8 video cuộn Nam tuần (đã có, owner tạo bằng ElevenLabs; bản chính `SFX-44_stream-village.mp3`; bản khác: take 2, 3; chưa nghe chọn):** suối dưới cầu đá, làng xa (SND-14, 20). Prompt và thời lượng: [Sound-Design §2](../../../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Sound-Design.md) |
| **`SFX-45`** | `'drone_low'` | `SFX-45_drone-low.mp3` | **`-26 dB`** | **AMN-8 video cuộn Nam tuần (đã có, owner tạo bằng ElevenLabs; bản chính `SFX-45_drone-low.mp3`; bản khác: take 2, 3; chưa nghe chọn):** nền trầm dâng rồi tắt (SND-02, 07, 09, 11, 16, 26, 33). Prompt và thời lượng: [Sound-Design §2](../../../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Sound-Design.md) |
| **`SFX-46`** | `'route_draw'` | `SFX-46_route-draw.mp3` | **`-28 dB`** | **AMN-8 video cuộn Nam tuần (đã có, owner tạo bằng ElevenLabs; bản chính `SFX-46_route-draw.mp3`; bản khác: take 2, 3; chưa nghe chọn):** nét bút vẽ đường trên giấy (SND-10, 12, 13). Prompt và thời lượng: [Sound-Design §2](../../../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Sound-Design.md) |
| **`SFX-47`** | `'footsteps_path'` | `SFX-47_footsteps-path.mp3` | **`-30 dB`** | **AMN-8 video cuộn Nam tuần (đã có, owner tạo bằng ElevenLabs; bản chính `SFX-47_footsteps-path.mp3`; bản khác: take 2, 3; chưa nghe chọn):** bước chân một người trên đường đất (SND-19, 20). Prompt và thời lượng: [Sound-Design §2](../../../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Sound-Design.md) |
| **`SFX-48`** | `'focus_breath'` | `SFX-48_focus-breath.mp3` | **`-30 dB`** | **AMN-8 (đã có, owner tạo bằng ElevenLabs 2026-11-16, prompt "Subtle cinematic focus"; bản chính `SFX-48_focus-breath.mp3` (đỉnh −27 dB), bản khác `SFX-48_focus-breath_take2.mp3` (đỉnh −32 dB, khẽ hơn); 2,0 s; chưa nghe chọn):** hơi thở khí và âm trầm ấm khi nền tối đi để nổi một chi tiết (hiệu ứng `FX-03`); thay tiếng chuông `SFX-02` ở các cảnh AMN-8 làm tối nền theo ý owner. Đặt khoảng 0,3 s trước khi nền bắt đầu tối; ở mức −26 dB đỉnh thật của Short vượt −1 dBTP (−0,9), ở −30 dB đạt (−1,2) |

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

## Prompt tạo SFX-09 đến SFX-33 (AMN-13)
**Cách tạo (theo [D-100](../../../Decisions/D-100_amn13-sound-self-made.md)):** dán nguyên prompt vào công cụ (ElevenLabs Sound Effects cho tiếng động, công cụ tạo nhạc cho BGM), đặt đúng số giây, tạo 2 hoặc 3 bản, chọn bằng tai bản sạch, không cường điệu, không có tiếng người; đặt tên đúng mã, bỏ vào thư mục này; tạo một lần, dùng lại cho mọi video của ngách. Prompt dưới đây chuyển từ Storyboard 0.3 của video Vịnh Bắc Bộ (đã xóa 2026-11-19, còn trong git).

| Mã | Khóa | Giây | Cảnh | dB | Prompt ElevenLabs (dán nguyên) |
|---|---|---|---|---|---|
| `SFX-09` | `night_sea` | 20, vòng | SC-1, SC-2 | −27 | `Heavy dark ocean swell at night with small fast boats, low steady engine rumble and wind, water slapping a hull, tense but restrained, loopable, no voices, no music, no explosions` |
| `SFX-10` | `river_harbor` | 20, vòng | SC-1 (Sông Gianh), SC-5 | −28 | `Calm tropical river estuary harbor in the morning, soft water against small boats, a few distant birds and faint ropes creaking, loopable, no voices, no music` |
| `SFX-11` | `radar_hum` | 12, vòng | SC-3 | −30 | `Quiet naval ship combat information center ambience, low steady electrical hum with a slow soft radar sweep ping about every three seconds, no voices, no alarms, loopable` |
| `SFX-12` | `hit_low` | 2 | SC-2, SC-5, SC-6 | −22 | `Single deep low sub-bass impact with short natural decay, cinematic documentary punctuation, not an explosion, no debris, no distortion` |
| `SFX-13` | `gun_far` | 1,5 mỗi tiếng | SC-2 | −26 | `A single distant naval deck gun report heard from across open water, dull thud with brief echo, no explosion, no whistling shell, no voices` |
| `SFX-14` | `plane_pass` | 6 | SC-2, SC-5 | −28 | `Distant propeller and jet aircraft passing high overhead over the sea, gradual approach and fade, no explosions, no voices` |
| `SFX-15` | `night_storm` | 20, vòng | SC-3 | −30 | `Dark open sea at night with a rolling swell, steady wind and distant low thunder rumble far away, no lightning crack, no explosions, no voices, loopable` |
| `SFX-16` | `sonar_ping` | 2 | SC-3 | −30 | `Single soft underwater sonar ping with gentle decay, distant, naval ship ambience, no voices` |
| `SFX-17` | `radio_static` | 15, vòng | SC-4 | −30 | `Faint shortwave radio static with occasional soft electronic crackle and very quiet intermittent tone bleeps, no voices, no music, loopable` |
| `SFX-18` | `room_murmur` | 15, vòng | SC-4, SC-5 | −30 | `Large press briefing room tone with very soft distant murmur of a crowd, quiet chairs and paper shuffling, no intelligible words, loopable` |
| `SFX-19` | `blast_far` | 3 | SC-5 (một lần) | −24 | `A single close but dull rocket detonation heard from a harbor, sharp initial thump then short ringing and muffled decay, no screaming, no voices` |
| `SFX-20` | `bow_spray` | 3 | SC-1 | −24 | `Heavy seawater spray slamming over the deck of a small fast boat in rough sea, one wave splash with foam and decay, no voices, no engine` |
| `SFX-21` | `hull_creak` | 4 | SC-1, SC-2 | −30 | `Slow metal and wood hull creaking of a small warship in swell, quiet, no voices, no music` |
| `SFX-22` | `boat_fast_pass` | 5 | SC-1, SC-2 | −26 | `A small fast torpedo boat engine passing at speed on open water, roaring then fading, spray and engine only, no voices, no explosion` |
| `SFX-23` | `torpedo_launch` | 2 mỗi lần | SC-2 (ba lần) | −24 | `Compressed air release and a heavy object slipping into water, short sharp launch then splash, no explosion, no voices` |
| `SFX-24` | `wind_deck` | 15, vòng | SC-3, SC-6 | −32 | `Steady cold sea wind across an open ship deck at night, low and continuous, no voices, no music, loopable` |
| `SFX-25` | `room_tone_quiet` | 15, vòng | SC-1 đến SC-6 (các chỗ lặng) | −38 | `Very quiet neutral room tone, almost silence with faint air movement, no voices, no hum, loopable` |
| `SFX-26` | `carrier_engines_far` | 8 | SC-4 cuối | −30 | `Distant aircraft engines starting up one after another on an aircraft carrier deck, far away across water, no voices, no explosions` |
| `SFX-27` | `teleprinter` | 4 | SC-3, SC-4 | −26 | `Old teleprinter machine clattering for a few seconds then a quiet carriage return, office room tone, no voices` |
| `SFX-28` | `paper_rustle` | 2 | SC-2, SC-4, SC-5 | −26 | `Soft rustle of official documents on a desk, a few papers shuffled and set down, quiet office, no voices` |
| `SFX-29` | `pen_scratch` | 3 | SC-5 | −28 | `A fountain pen signing a document, scratch of pen nib on paper, quiet room, no voices` |
| `SFX-30` | `key_tap` | 0,5 | mọi thẻ chữ | −24 | `Single typewriter key strike, dry and short, quiet room, no echo, no voices` |
| `SFX-31` | `film_projector` | 10, vòng | SC-4, SC-5 (lót dưới clip phim) | −32 | `Quiet old 16mm film projector running with soft mechanical clatter and faint flutter, no voices, no music, loopable` |
| `SFX-32` | `clock_tick_slow` | 12, vòng | SC-3 cuối | −32 | `Slow steady wall clock ticking in a quiet room, one tick per second, dry, no chime, no voices, loopable` |
| `SFX-33` | `whoosh_dark` | 1,5 | SC-1, SC-2 (quét hai phía) | −20 | `Low dark cinematic air whoosh transition, short and smooth, no metallic hiss, no voices` |
