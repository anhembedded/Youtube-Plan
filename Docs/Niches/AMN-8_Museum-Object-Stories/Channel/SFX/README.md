# Thư viện Tiếng động Dùng chung của Kênh (`CH-11` — Channel Sound Effects Library)

| Trường | Giá trị |
| :--- | :--- |
| Mã chuẩn kênh | **`CH-11`** ([`../README.md`](../README.md)) |
| Trạng thái | **Chính thức (Official)** — Tạo 1 lần trên ElevenLabs Sound Effects (gói Starter, bản quyền thương mại), dùng lại cho mọi video của kênh |
| Thư mục lưu file | `Docs/Niches/AMN-8_Museum-Object-Stories/Channel/SFX/` |
| Công cụ ghép âm | `.agents/skills/produce-video/scripts/render_lib.py` (`R.sound(kind, t, dur, db)`) |
| Quyết định liên quan | [D-039](../../../../Decisions/D-039_sound-effects-synthesised.md), [D-006](../../../../Decisions/D-006_use-elevenlabs-starter-for-pilot.md), [D-028](../../../../Decisions/D-028_store-videos-and-assistant-final-edit.md), [D-033](../../../../Decisions/D-033_trust-signals-and-c2pa.md) |

## At a glance
| | |
| :--- | :--- |
| Mục đích | Thay thế tiếng động tổng hợp bằng toán học (`numpy`) bằng một bộ file tiếng động thật, ấm, chuẩn phim tài liệu bảo tàng, tạo sẵn từ ElevenLabs Sound Effects và dùng chung xuyên suốt các video để tiết kiệm credit và thời gian của owner |
| Quy tắc âm lượng | Mọi tiếng động được chuẩn hóa theo độ lớn thực tế (RMS) của giọng đọc trong từng video để không bao giờ lấn át lời kể: `whoosh` (`-17 dB`), `chime` (`-15 dB`), `sea` (`-27 dB`), `paper` (`-18 dB`), `card` (`-16 dB`) |
| Quy tắc C2PA (`CH-9`) | File tải từ ElevenLabs có thể mang siêu dữ liệu C2PA; khi ghép qua `render_lib.py` (`ffmpeg` sang `.wav` PCM rồi nén AAC vào `.mp4`), toàn bộ siêu dữ liệu C2PA bị loại bỏ tự động (`grep -c -a c2pa` trên bản `.mp4` cuối = `0`) |

---

## 1. Danh mục Chỉ mục Tiếng động của Kênh (`SFX-01` đến `SFX-05`)

> **Hướng dẫn cho Owner khi tạo trên web ElevenLabs (`Sound Effects`):**
> 1. Mở **ElevenLabs** $\rightarrow$ mục **Sound Effects**.
> 2. Copy nguyên văn câu **Prompt tiếng Anh** ở bảng mục 2 bên dưới, chọn **Duration** tương ứng và tải file `.mp3` về.
> 3. Đặt tên file đúng cột **Tên file trong `Channel/SFX/`** (ví dụ `SFX-01_whoosh-soft.mp3`) và bỏ vào thư mục `Docs/Niches/AMN-8_Museum-Object-Stories/Channel/SFX/`.
> 4. Ba mã **`SFX-01`**, **`SFX-02`**, **`SFX-03`** là **cần ngay cho Video 02**; hai mã **`SFX-04`**, **`SFX-05`** là tùy chọn mở rộng cho các video sau.

| Mã ID | Khóa gọi trong code (`kind`) | Tên file trong `Channel/SFX/` | Mức âm chuẩn (so với giọng) | Trạng thái & Nơi dùng |
| :--- | :--- | :--- | :--- | :--- |
| **`SFX-01`** | `'whoosh'` | `SFX-01_whoosh-soft.mp3` | **`-19 dB`** | **Cần ngay (Video 02+):** Cú máy phóng cận (`R.move` từ toàn cảnh vào chi tiết ở `SC-2`, `SC-3`, `SC-4`, `SC-5`, `SC-6`, `SC-8`, `SC-11`) |
| **`SFX-02`** | `'chime'` | `SFX-02_chime-spotlight.mp3` | **`-20 dB`** | **Cần ngay (Video 02+):** Điểm nhấn nhẹ ở nhịp nghỉ trước khi rọi sáng (`R.spot`) vào chi tiết phát hiện (`SC-2`, `SC-4`, `SC-9`, `SC-11`) |
| **`SFX-03`** | `'sea'` | `SFX-03_sea-waves.mp3` | **`-27 dB`** | **Cần ngay (Video 02):** Tiếng sóng biển và thân tàu gỗ rất nhẹ làm nền dưới cảnh con tàu Bồ Đào Nha (`SC-3`, `SC-6`) |
| **`SFX-04`** | `'tick'` | `SFX-04_tick-card.mp3` | **`-22 dB`** | **Cần ngay (Video 02+):** Tiếng chuyển thẻ chữ / đổi bố cục nhẹ (`SC-5`, `SC-6`, `SC-8`, `SC-9`, `SC-10`, `SC-11`) |
| **`SFX-05`** | `'card'` | `SFX-05_card-close.mp3` | **`-16 dB`** | **Dự phòng (Video 03+):** Âm trầm ấm khép lại video khi hiện thẻ thông tin hiện vật cuối video (`CH-9`) |

---

## 2. Prompt chuẩn để Owner dán vào ElevenLabs Sound Effects

| Mã ID | Thời lượng đặt trên ElevenLabs | Prompt tiếng Anh (Copy & Paste vào ElevenLabs Sound Effects) | Ghi chú chọn bản (khi nghe thử trên ElevenLabs) |
| :--- | :--- | :--- | :--- |
| **`SFX-01`** | **2.0 giây** | `Soft, warm, low-pitched cinematic air whoosh transition, gentle felt camera movement in a quiet museum room, subtle and smooth, no harsh high frequencies or metallic hiss` | Chọn bản nghe trầm, êm như luồng gió nhẹ lướt qua vải/giấy, không có tiếng rít kim loại hay tiếng xì trắng |
| **`SFX-02`** | **2.5 giây** | `Single soft warm antique bronze bell or gentle wooden marimba harmonic note, quiet documentary discovery accent, warm resonance with natural decay, not bright or electronic` | Chọn bản chỉ có **1 nốt đơn** ấm, ngân tự nhiên rồi tắt dần, không chọn bản có giai điệu nhiều nốt |
| **`SFX-03`** | **12.0 giây** | `Gentle calm ocean waves lapping softly against an old wooden sailing ship hull, distant and peaceful maritime ambience, smooth continuous loopable texture, no seagulls or storm` | Chọn bản tiếng nước vỗ đều, êm, không có tiếng chim hải âu kêu chói hay tiếng gió bão lớn |
| **`SFX-04`** | **0.5 giây** *(hoặc ngắn nhất)* | `Single subtle soft wooden page tap or quiet museum display card click, warm tactile UI transition sound, very short and clean, no metallic snap` | **Cần cho bản v9:** Chọn bản chỉ có 1 tiếng chạm gỗ/giấy cực ngắn và ấm khi đổi thẻ chữ trên màn hình |
| **`SFX-05`** | **3.0 giây** | `Soft, deep, warm resonant low piano felt chord or subtle cello harmonic swell for a calm documentary ending card, gentle fade out` | (Tùy chọn) Chọn bản âm trầm ấm để đặt ở giây bắt đầu thẻ hiện vật cuối video |

---

## 3. Cách công cụ dựng (`render_lib.py`) sử dụng thư mục này

1. Khi kịch bản dựng (`segments.py`) gọi `R.sound('whoosh', t, dur)`, hàm `mix_sfx()` trong `.agents/skills/produce-video/scripts/render_lib.py` sẽ tự động tìm file tương ứng (`SFX-01_whoosh-soft.mp3` hoặc `.wav`) trong `Docs/Niches/AMN-8_Museum-Object-Stories/Channel/SFX/`.
2. Nếu tìm thấy file trong `Channel/SFX/`:
   - Công cụ tự động giải mã về chuẩn `48 kHz mono`, cắt hoặc lặp mượt (với hiệu ứng nền dài như `'sea'`) kèm fade-in/fade-out theo đúng `dur`, và cân chỉnh biên độ RMS theo bảng `SFX_DB` (`-17 dB`, `-15 dB`, `-27 dB` dưới giọng đọc).
3. Nếu chưa có file trong `Channel/SFX/`:
   - Công cụ in dòng nhắc `[SFX] Missing SFX-01_whoosh-soft in Channel/SFX/, using fallback synth` và tạm dùng âm tổng hợp dự phòng để không làm gãy quy trình kiểm thử.
4. Khi cần thêm một hiệu ứng âm thanh mới cho các video sau:
   - Đăng ký mã `SFX-nn` mới vào bảng §1 và §2 của tệp này trước, sau đó tải file vào `Channel/SFX/` và khai báo khóa trong `SFX_FILES` của `render_lib.py`. Không lưu lẻ tẻ file tiếng động dùng chung vào thư mục `clips/` của từng video.

