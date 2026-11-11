# Thư viện Tiếng động Dùng chung Cấp Dự án (`SFX-01` đến `SFX-08`)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.3 (2026-11-11): Bổ sung `SFX-08` (`'bowl'`, chuông xoay Mật tông / chuông đồng thiền trầm ngân sâu cho hiện vật Phật giáo) · 1.2 (2026-11-11): `SFX-07` · 1.1 (2026-11-11): `SFX-06` · 1.0 (2026-11-07) |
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

## 1. Sổ Đăng ký Chỉ mục Tiếng động (`SFX-01` đến `SFX-08`)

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

