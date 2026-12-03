# 06b — Thiết kế Âm thanh (Audio Design · Bản 0.2 Tiết chế)

<!-- SCHEMA: AUDIO_DESIGN_V2 -->
- **Video:** Tượng Hoàng hậu Trịnh Thị Ngọc Trúc (`queen-trinh-thi-ngoc-truc-2026`)
- **Định dạng:** Bản ngắn 9:16 TikTok / Shorts / Reels (`120 giây`)
- **Ngách:** AMN-8 — Museum Object Stories (`Objects of Asia`)
- **Ngày lập:** 2026-11-22 (cập nhật Bản 0.2 — tiết chế SFX theo review của Owner)
- **Trạng thái:** 🟡 Draft · Chờ file giọng đọc (`05b`) để trộn và đo `−14 LUFS`
- **Căn cứ:** [Storyboard Bản 0.2](06_VISUAL_STORYBOARD.md) · [Kế hoạch giọng đọc](vi/05b_VOICE_PRODUCTION.md) · [Kho BGM](../../../../../Resources/Audio/BGM/README.md) · [Kho SFX](../../../../../Resources/Audio/SFX/README.md)

---

## 1. Bốn lớp Âm thanh (Nguyên tắc tiết chế: chỉ nhấn vào thay đổi có ý nghĩa)

| Lớp | Thiết kế |
| :--- | :--- |
| **VO (Giọng đọc)** | Bản tiếng Việt (`vi/05_SCRIPT.md` Bản 0.2, `266 từ` chia theo `B01`–`B09`), giữ chuẩn `−14 LUFS`. |
| **BGM (Nhạc nền — [D-117](../../../../../Decisions/D-117_amn8-southern-tour-background-music-required.md))** | Dùng **`BGM-02`** (`BGM-02_piano-cello-history-take1.mp3` — piano & cello trầm ấm, tránh nhạc phương Đông gượng ép như `BGM-06` theo [`Editorial-and-Trust §12`](../../../Channel/Editorial-and-Trust.md#12-quy-tắc-vận-hành-và-kiểm-tra-sản-xuất-amn-8-bổ-sung-2026-11-15)) hoặc bản tạo mới **`BGM-20`** (mới, §4) chạy êm dưới lời ở `−24 dB` dưới VO; giữ ổn định qua `B05–B06`; chuyển hòa âm nhẹ ở `B07` (`S10`); rút nhẹ xuống ở `B09` (`S13`); fade-out vào `B10` (`S14`). |
| **Ambience (Nền không gian)** | `SFX-25` (`SFX-25_room-tone-quiet.mp3`) giữ ở mức `−36 dBFS` dưới toàn bộ phần phòng trưng bày và trong 2 khoảng lặng nhận thức (`S04`, `S12`). |
| **SFX / Foley (Tiết chế tối đa)** | **Đã bỏ** `SFX-02` (chime ở `B03`), `SFX-01` (whoosh ở `B04`), `SFX-04` (tick ở `B06`), và **đã tắt `SFX-05` + `SFX-07` ở `S14` (`end-card`)** theo chỉ đạo của Owner (`2026-11-22`). Chỉ giữ `SFX-08` (`singing_bowl`) nhẹ và ngắn ở mở đầu `S01` và ở khoảnh khắc nhận thức `S12` (`B08`). |

Mục tiêu bản xuất: **`−14 LUFS ±1`** và **True Peak `≤ −1.0 dBTP`**.

---

## 2. Khoảng lặng và Phần kết

| Beat / Shot | Vai trò | Xử lý |
| :--- | :--- | :--- |
| **`B02` (`S04`)** | Khoảng lặng nhận thức 1 | Tắt VO, hạ nhẹ `BGM-02` / `BGM-20` (mới) xuống `−30 dB`, giữ `SFX-25` (`−36 dBFS`) để người xem nhìn toàn thân pho tượng sau câu hỏi đầu. |
| **`B08` (`S12`)** | Khoảng lặng nhận thức 2 | Tắt VO, hạ `BGM-02` / `BGM-20` (mới) xuống `−30 dB`, giữ `SFX-25` (`−36 dBFS`) ngay sau khi giải mã xong ý nghĩa *tượng hậu Phật*. |
| **`B10` (`S14`)** | Thẻ hồ sơ bảo tàng | Không lời, không chèn SFX; chỉ giữ đuôi fade-out `BGM-20` + `SFX-25`. |

---

## 3. Bảng Cue Âm thanh theo Từng Shot (`S01`–`S14`)

| Shot | Mốc | VO | BGM | Nền (`Ambience`) | SFX / Foley |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **`S01`** | `0:00 – 0:03` | `B01` theo `05b` | `BGM-02` (hoặc `BGM-20` mới), fade-in `−24 dB` dưới VO | `SFX-25`, `−36 dBFS` | `SFX-08` (`singing_bowl`), `−24 dB` (nhẹ, ngắn) |
| **`S02`** | `0:03 – 0:08` | `B01` theo `05b` | `BGM-02` / `BGM-20` (mới), `−24 dB` dưới VO | `SFX-25`, `−36 dBFS` | — |
| **`S03`** | `0:08 – 0:13.5` | `B02` theo `05b` | `BGM-02` / `BGM-20` (mới), `−24 dB` dưới VO | `SFX-25`, `−36 dBFS` | — |
| **`S04`** | `0:13.5 – 0:15` | — *(Khoảng lặng 1)* | `BGM-02` / `BGM-20` (mới) hạ `−30 dB` | `SFX-25`, `−36 dBFS` | — |
| **`S05`** | `0:15 – 0:25` | `B03` theo `05b` | `BGM-02` / `BGM-20` (mới), `−24 dB` dưới VO | `SFX-25`, `−36 dBFS` | — *(đã bỏ chime)* |
| **`S06`** | `0:25 – 0:35` | `B04` theo `05b` | `BGM-02` / `BGM-20` (mới), `−24 dB` dưới VO | `SFX-25`, `−36 dBFS` | — *(đã bỏ whoosh)* |
| **`S07`** | `0:35 – 0:48` | `B05` theo `05b` | `BGM-02` / `BGM-20` (mới), ổn định `−24 dB` | `SFX-25`, `−36 dBFS` | — |
| **`S08`** | `0:48 – 0:56` | `B06` theo `05b` | `BGM-02` / `BGM-20` (mới), ổn định `−24 dB` | `SFX-25`, `−36 dBFS` | — *(đã bỏ tick)* |
| **`S09`** | `0:56 – 1:05` | `B06` theo `05b` | `BGM-02` / `BGM-20` (mới), ổn định `−24 dB` | `SFX-25`, `−36 dBFS` | — |
| **`S10`** | `1:05 – 1:25` | `B07` theo `05b` | `BGM-02` / `BGM-20` (mới) đổi hòa âm nhẹ | `SFX-25`, `−36 dBFS` | — |
| **`S11`** | `1:25 – 1:33` | `B08` theo `05b` | `BGM-02` / `BGM-20` (mới), `−24 dB` dưới VO | `SFX-25`, `−36 dBFS` | — |
| **`S12`** | `1:33 – 1:48` | `B08` theo `05b` + *(Khoảng lặng 2)* | `BGM-02` / `BGM-20` (mới) hạ `−30 dB` cuối shot | `SFX-25`, `−36 dBFS` | `SFX-08` (`singing_bowl`), `−22 dB` ở khoảnh khắc nhận thức |
| **`S13`** | `1:48 – 1:55` | `B09` theo `05b` | Rút `BGM-02` (hoặc `BGM-20` mới) xuống `−28 dB` | `SFX-25`, `−36 dBFS` | — |
| **`S14`** | `1:55 – 2:00` | — *(Thẻ hồ sơ)* | Fade-out `BGM-20` | `SFX-25`, fade-out cuối | — *(đã tắt `SFX-05`, `SFX-07` theo yêu cầu Owner)* |

---

## 4. Yêu cầu Nhạc nền Mới cho Video này (`BGM-20` — Trình Owner tạo hoặc chọn dùng sẵn `BGM-02`)

Để có bản nhạc nền vừa khít không khí **bảo tàng trang nghiêm, trầm lắng và tinh tế** (tuân thủ `Editorial-and-Trust §12.1`: **không dùng nhạc phương Đông gượng ép** kiểu ngũ cung sáo trúc mô phỏng), Owner có thể tạo mới **`BGM-20`** (`120 giây`, `2–3` take rồi lưu vào `Docs/Resources/Audio/BGM/BGM-20_lacquer-queen-contemplative_take1.mp3`), hoặc dùng ngay **`BGM-02`** (`piano-cello-history`) đã có sẵn trong kho:

- **Prompt tiếng Anh chuẩn (Copy & Paste vào công cụ tạo nhạc AI):**
  > `introspective historical museum documentary score, warm solo cello and sparse soft acoustic piano notes, subtle ambient string pad, serene and reverent quiet gallery atmosphere, slow 60 bpm, instrumental only, no drums, no percussion, no vocals, no cliché pentatonic flute, generous space for voiceover`
- **Tiêu chí chọn bản khi nghe thử:** Không trống, không giai điệu dồn dập tranh chấp giọng đọc, dải trung nhẹ thoáng để giọng đọc tiếng Việt nổi rõ; nếu chưa tạo kịp thì dùng ngay `BGM-02` có sẵn trong kho.
