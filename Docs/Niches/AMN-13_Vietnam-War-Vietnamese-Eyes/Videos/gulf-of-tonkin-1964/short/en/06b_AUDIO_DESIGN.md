# 06b — Bản Thiết kế Âm thanh (Audio Design) — Short "Two Readings, One Report"

- **Video:** Sự kiện Vịnh Bắc Bộ 1964 (`gulf-of-tonkin-1964`)
- **Định dạng:** short (9:16, 73 giây theo lịch của kịch bản)
- **Ngách:** AMN-13 (Where They Stood: Vietnam War)
- **Ngày lập:** 2026-11-19; viết lại cùng ngày để theo dòng **Audio Cue** của [`05_SCRIPT.md`](05_SCRIPT.md) (bản đầu thêm một lớp nhạc nền liên tục mà kịch bản không có)
- **Cổng chất lượng:** `QG-6` (đồng hành cùng [06_VISUAL_STORYBOARD.md](06_VISUAL_STORYBOARD.md))
- **Trạng thái:** 🟢 Owner đã duyệt Tầng 6 (*"Duyệt Tầng 6"*, chat, 2026-11-19); mới là kế hoạch, chưa phối thử

---

## 1. Định hướng

- **Âm thanh đi theo kịch bản:** mỗi beat thực hiện đúng dòng Audio Cue của kịch bản (B01 nhiễu vô tuyến và một nốt dây trầm; B02 biển, gió, một tiếng sonar, teletype; B03 teletype dừng, im lặng, một tiếng đánh; B04 dây trầm dưới giọng, tiếng động cơ xa ở câu cuối; B05 chỉ tiếng phòng và một nốt cello giữ dài ở câu cuối; B06 nhiễu mờ ra, im lặng 1 giây). Không có nhạc nền liên tục.
- **Kỷ luật trung thực ([`02_EVIDENCE_RULES.md` §4.1](../../../../rules/02_EVIDENCE_RULES.md)):** không có tiếng súng, nổ hay tiếng người; không có tư liệu âm thanh thật của đêm 4/8.
- **Khoảng lặng:** 2 giây ở S06 (Owner chọn 2 giây, đổi từ 1 đến 1,5 giây của kịch bản, 2026-11-19) và 1 giây cuối ở S13. Không để mất âm hoàn toàn: giữ nền `SFX-25` ở −38 dB.
- **Âm thanh tự chế, có sẵn trong thư viện** ([D-100](../../../../../../Decisions/D-100_amn13-sound-self-made.md), `Docs/Resources/Audio/`).

## 2. Mức và giọng

- Giọng đọc `−14 LUFS`, True Peak `≤ −1.0 dBFS`; nhạc và nền hạ thêm `−4` đến `−6 dB` khi có giọng. Giọng chưa chọn, chưa tạo ([`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md)).

## 3. Bản đồ âm theo shot (theo Audio Cue của kịch bản)

| Shot | Beat | Cue của kịch bản | Tệp và mức |
| :---: | :---: | :--- | :--- |
| S01 | B01 | Nhiễu vô tuyến khẽ; một nốt dây trầm, không dâng | `SFX-17` radio-static −34 dB; một nốt dây ngắn lấy từ `BGM-08` (mở đầu), −26 dB; `SFX-27` teleprinter theo chữ hiện −26 dB |
| S02 | B01 | như trên | như trên (nhiễu khẽ tiếp tục) |
| S03 | B02 | Biển và gió xa | `SFX-09` night-sea −27 dB (gió: `SFX-24` wind-deck −32 dB) |
| S04 | B02 | Một tiếng sonar, rồi teletype khi cung sóng hiện | `SFX-16` sonar-ping −22 dB một lần; `SFX-27` ngắt quãng −28 dB |
| S05 | B03 | (trang 1; giọng đọc) | Nền `SFX-25` −38 dB; không nhạc |
| S06 | B03 | Teletype dừng; im lặng 2 giây (Owner chọn) | Chỉ `SFX-25` −38 dB |
| S07 | B03 | Một tiếng đánh kim loại | **Một** tiếng khi vào shot. Chưa có tệp "kim loại" đã nghe: ứng viên `SFX-08` singing-bowl, `SFX-02` chime-spotlight, hoặc `SFX-12` hit-low; chọn bằng tai khi phối thử |
| S08 | B03 | (thẻ trống) | `SFX-04` tick-card −30 dB khi nhãn hiện |
| S09 | B04 | Dây trầm dưới giọng | `BGM-10` office-night −28 dB (có giọng) |
| S10 | B04 | Tiếng động cơ xa chỉ ở câu cuối | `SFX-26` carrier-engines-far −32 dB, chỉ ở câu "The next day…"; `BGM-10` mờ ra |
| S11 | B05 | Chỉ tiếng phòng | `SFX-25` −36 dB; không nhạc |
| S12 | B05 | Một nốt cello giữ dài dưới câu cuối | Một nốt giữ dài lấy từ `BGM-11` reflective-end, −26 dB, chỉ ở câu cuối |
| S13 | B06 | Nhiễu mờ ra; im lặng 1 giây | `SFX-17` mờ ra, rồi `SFX-25` −38 dB trong 1 giây cuối |

## 4. Kiểm tra trước cổng QG-6
- [x] Mọi beat thực hiện đúng dòng Audio Cue của kịch bản; không thêm lớp nhạc nền liên tục.
- [x] Không có tiếng súng, nổ hay tiếng người; chỉ điện báo, teletype, nhiễu, biển đêm, im lặng.
- [x] Mọi tệp nêu có trong `Docs/Resources/Audio/` (BGM mỗi tệp 30 giây; chỉ lấy một nốt ngắn ở S01 và S12, và `BGM-10` phủ S09 đến S10 trong 13 giây).
- [x] Có nền ở các khoảng lặng (`SFX-25`).
- [ ] Chưa phối thử và chưa nghe: mức dB là mức theo kế hoạch của bản dài; tiếng đánh kim loại ở S07 chưa chọn.
- [x] Owner xem Tầng 6: duyệt ngày 2026-11-19.
