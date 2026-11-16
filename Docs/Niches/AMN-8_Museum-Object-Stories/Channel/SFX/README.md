# Thư viện Tiếng động Dùng chung của Kênh (`CH-11` — Channel Sound Effects Library)

| Trường | Giá trị |
| :--- | :--- |
| Mã chuẩn kênh | **`CH-11`** ([`../README.md`](../README.md)) |
| Trạng thái | **Chính thức (Official)** — Tạo 1 lần trên ElevenLabs Sound Effects (gói Starter, bản quyền thương mại), dùng lại cho mọi video của kênh |
| Thư mục lưu file | `Docs/Resources/Audio/SFX/` (kho chính dùng chung dự án); thư mục `Channel/SFX/` là bản sao lưu vết lịch sử |
| Công cụ ghép âm | `.agents/skills/produce-video/scripts/render_lib.py` (`R.sound(kind, t, dur, db)`), `vidkit` |
| Quyết định liên quan | [D-039](../../../../Decisions/D-039_sound-effects-synthesised.md), [D-006](../../../../Decisions/D-006_use-elevenlabs-starter-for-pilot.md), [D-028](../../../../Decisions/D-028_store-videos-and-assistant-final-edit.md), [D-033](../../../../Decisions/D-033_trust-signals-and-c2pa.md) |

> [!NOTE]
> Kho lưu trữ file âm thanh SFX tập trung dùng chung cho toàn dự án nằm tại [Docs/Resources/Audio/SFX/](../../../../Resources/Audio/SFX/README.md) (`SFX-01` đến `SFX-48`, D-039). Thư mục này giữ vai trò chỉ mục lưu vết cho chuẩn `CH-11` của kênh AMN-8.

## At a glance
| | |
| :--- | :--- |
| Mục đích | Thay thế tiếng động tổng hợp bằng toán học (`numpy`) bằng một bộ file tiếng động thật, ấm, chuẩn phim tài liệu bảo tàng, tạo sẵn từ ElevenLabs Sound Effects và dùng chung xuyên suốt các video để tiết kiệm credit và thời gian của owner |
| Quy tắc âm lượng | Mọi tiếng động được chuẩn hóa theo độ lớn thực tế (RMS) của giọng đọc trong từng video để không bao giờ lấn át lời kể: `whoosh` (`-19 dB`), `chime` (`-20 dB`), `sea` (`-27 dB`), `tick` (`-22 dB`), `card` (`-16 dB`), `ceramic` (`-18 dB`), `linger` (`-16 dB`), `bowl` (`-22 dB`) |
| Quy tắc kết video (owner, 2026-11-11) | Cuối mọi video `AMN-8` dùng chung **`SFX-07` (`'linger'`)** — âm mong lung, hồi tưởng, tiếc nuối quá khứ và dang dở, trải vào đoạn thẻ kết 4 giây cuối |
| Quy tắc C2PA (`CH-9`) | File tải từ ElevenLabs có thể mang siêu dữ liệu C2PA; khi ghép qua `render_lib.py` (`ffmpeg` sang `.wav` PCM rồi nén AAC vào `.mp4`), toàn bộ siêu dữ liệu C2PA bị loại bỏ tự động (`grep -c -a c2pa` trên bản `.mp4` cuối = `0`) |

---

## 1. Danh mục Chỉ mục Tiếng động của Kênh (`SFX-01` đến `SFX-08`)

> **Hướng dẫn cho Owner khi tạo trên web ElevenLabs (`Sound Effects`):**
> 1. Mở **ElevenLabs** $\rightarrow$ mục **Sound Effects**.
> 2. Copy nguyên văn câu **Prompt tiếng Anh** ở bảng mục 2 bên dưới, chọn **Duration** tương ứng và tải file `.mp3` về.
> 3. Đặt tên file đúng cột **Tên file** (ví dụ `SFX-08_singing-bowl.mp3`) và bỏ vào `Docs/Resources/Audio/SFX/` (và `Docs/Niches/AMN-8_Museum-Object-Stories/Channel/SFX/` nếu giữ bản sao theo kênh).
> 4. `SFX-01`..`SFX-06` đã có file sẵn; `SFX-07` là hiệu ứng kết mong lung / hồi tưởng / dang dở cuối mọi video; **`SFX-08`** là tiếng chuông xoay Mật tông / chuông đồng thiền cho hiện vật Phật giáo.

| Mã ID | Khóa gọi trong code (`kind`) | Tên file trong `Channel/SFX/` | Mức âm chuẩn (so với giọng) | Trạng thái & Nơi dùng |
| :--- | :--- | :--- | :--- | :--- |
| **`SFX-01`** | `'whoosh'` | `SFX-01_whoosh-soft.mp3` | **`-19 dB`** | **Đã có:** Cú máy phóng cận (`R.move`) và chuyển cảnh giữa các khung |
| **`SFX-02`** | `'chime'` | `SFX-02_chime-spotlight.mp3` | **`-20 dB`** | **Đã có:** Điểm nhấn nhẹ ở nhịp nghỉ trước khi rọi sáng (`R.spot`) vào chi tiết phát hiện |
| **`SFX-03`** | `'sea'` | `SFX-03_sea-waves.mp3` | **`-27 dB`** | **Đã có:** Tiếng sóng biển nhẹ làm nền dưới các cảnh hàng hải, bản đồ viễn dương |
| **`SFX-04`** | `'tick'` | `SFX-04_tick-card.mp3` | **`-22 dB`** | **Đã có:** Tiếng chuyển thẻ chữ / đổi bố cục / chấm bản đồ nhẹ |
| **`SFX-05`** | `'card'` | `SFX-05_card-close.mp3` | **`-16 dB`** | **Đã có:** Âm trầm ấm khép lại video khi hiện thẻ thông tin hiện vật cuối video (`CH-9`) |
| **`SFX-06`** | `'ceramic'` | `SFX-06_ceramic-resonance.mp3` | **`-18 dB`** | **Đã có (`Docs/Resources/Audio/SFX/`):** Tiếng gõ tay thật khẽ, ấm lên gốm sành men khi soi cổ/chân đế hoặc chuyển sang hiện vật gốm đối chứng |
| **`SFX-07`** | `'linger'` | `SFX-07_wistful-linger.mp3` | **`-16 dB`** | **Đã có (`Docs/Resources/Audio/SFX/`):** Tiêu chí chung cuối mọi video AMN-8 — âm kết mong lung, hồi tưởng, tiếc nuối quá khứ và dang dở, trải ở `4 giây` cuối cùng thẻ hiện vật |
| **`SFX-08`** | `'bowl'` / `'singing_bowl'` | `SFX-08_singing-bowl.mp3` | **`-22 dB`** | **Đã có (`Docs/Resources/Audio/SFX/`):** Tiếng chuông xoay đồng Tây Tạng (Tibetan singing bowl) gõ đơn, ngân sâu trầm ấm với dải sóng điều biến chậm 2,2 Hz, ngân dài 3,5 giây tan dần vào tĩnh lặng. Dùng khi ngắm tượng Phật ngồi thiền, rọi sáng tán lá Bồ đề hoặc mở ra cõi Báo thân Mật tông. |

---

## 2. Prompt chuẩn để Owner dán vào ElevenLabs Sound Effects

| Mã ID | Thời lượng đặt trên ElevenLabs | Prompt tiếng Anh (Copy & Paste vào ElevenLabs Sound Effects) | Ghi chú chọn bản (khi nghe thử trên ElevenLabs) |
| :--- | :--- | :--- | :--- |
| **`SFX-01`** | **2.0 giây** | `Soft, warm, low-pitched cinematic air whoosh transition, gentle felt camera movement in a quiet museum room, subtle and smooth, no harsh high frequencies or metallic hiss` | Chọn bản nghe trầm, êm như luồng gió nhẹ lướt qua vải/giấy, không có tiếng rít kim loại hay tiếng xì trắng |
| **`SFX-02`** | **2.5 giây** | `Single soft warm antique bronze bell or gentle wooden marimba harmonic note, quiet documentary discovery accent, warm resonance with natural decay, not bright or electronic` | Chọn bản chỉ có **1 nốt đơn** ấm, ngân tự nhiên rồi tắt dần, không chọn bản có giai điệu nhiều nốt |
| **`SFX-03`** | **12.0 giây** | `Gentle calm ocean waves lapping softly against an old wooden sailing ship hull, distant and peaceful maritime ambience, smooth continuous loopable texture, no seagulls or storm` | Chọn bản tiếng nước vỗ đều, êm, không có tiếng chim hải âu kêu chói hay tiếng gió bão lớn |
| **`SFX-04`** | **0.5 giây** *(hoặc ngắn nhất)* | `Single subtle soft wooden page tap or quiet museum display card click, warm tactile UI transition sound, very short and clean, no metallic snap` | Chọn bản chỉ có 1 tiếng chạm gỗ/giấy cực ngắn và ấm khi đổi thẻ chữ trên màn hình |
| **`SFX-05`** | **3.0 giây** | `Soft, deep, warm resonant low piano felt chord or subtle cello harmonic swell for a calm documentary ending card, gentle fade out` | Chọn bản âm trầm ấm để đặt ở giây bắt đầu thẻ hiện vật cuối video |
| **`SFX-06`** | **1.2 giây** | `Single gentle knuckle tap on a glazed antique stoneware ceramic jar in a quiet museum room, warm muted hollow porcelain resonance with natural soft decay, subtle tactile acoustic sound, no sharp metallic clink or echo` | Chọn bản chỉ có **1 tiếng gõ tay thật khẽ, trầm ấm** lên thân gốm (nghe có độ ấm đặc trưng của gốm sành, không kêu leng keng chói như thủy tinh) |
| **`SFX-07`** | **4.0 giây** | `Wistful, bittersweet unresolved felt piano note and faint distant bowed cello harmonic, melancholic nostalgic museum atmosphere, gentle lingering reverb trailing off into silence as if a memory remains unfinished, subtle acoustic texture, no full resolution or melody` | Chọn bản nghe **mong lung, trầm ấm, mang cảm giác hồi tưởng/tiếc nuối quá khứ và ngân treo lơ lửng, dang dở** (tránh hợp âm kết tròn hay nhạc giai điệu) |
| **`SFX-08`** | **3.5 giây** | `Single deep warm Tibetan singing bowl strike with long meditative harmonic resonance in a quiet temple room, peaceful spiritual Buddhist ambient tone, slow smooth natural decay into silence, warm acoustic bronze, no harsh mallet click, no electronic distortion` | Chọn bản chỉ có **1 tiếng gõ chuông xoay bằng vồ nỉ êm**, âm ngân trầm sâu (~216 Hz) rung đều đặn, không có tạp âm gõ đanh chói |

---

## 3. Cách công cụ dựng (`render_lib.py`) sử dụng thư mục này

1. Khi kịch bản dựng (`segments.py`) gọi `R.sound('whoosh', t, dur)`, hàm `mix_sfx()` trong `.agents/skills/produce-video/scripts/render_lib.py` sẽ tự động tìm file tương ứng (`SFX-01_whoosh-soft.mp3` hoặc `.wav`) trong `Docs/Niches/AMN-8_Museum-Object-Stories/Channel/SFX/`.
2. Nếu tìm thấy file trong `Channel/SFX/`:
   - Công cụ tự động giải mã về chuẩn `48 kHz mono`, cắt hoặc lặp mượt (với hiệu ứng nền dài như `'sea'`) kèm fade-in/fade-out theo đúng `dur`, và cân chỉnh biên độ RMS theo bảng `SFX_DB` (`-17 dB`, `-15 dB`, `-27 dB` dưới giọng đọc).
3. Nếu chưa có file trong `Channel/SFX/`:
   - Công cụ in dòng nhắc `[SFX] Missing SFX-01_whoosh-soft in Channel/SFX/, using fallback synth` và tạm dùng âm tổng hợp dự phòng để không làm gãy quy trình kiểm thử.
4. Khi cần thêm một hiệu ứng âm thanh mới cho các video sau:
   - Đăng ký mã `SFX-nn` mới vào bảng §1 và §2 của tệp này trước, sau đó tải file vào `Channel/SFX/` và khai báo khóa trong `SFX_FILES` của `render_lib.py`. Không lưu lẻ tẻ file tiếng động dùng chung vào thư mục `clips/` của từng video.

