# 06b — Thiết kế Âm thanh (Audio Design & 4-Layer Mix — Bản ngắn 9:16)

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: AUDIO_OVERVIEW, AUDIO_SPECIFICATION_TABLE -->
- **Video:** The Tanks and Armored Vehicles of the Vietnam War — Funnel Short (`tanks-and-armored-vehicles-of-vietnam-war`)
- **Định dạng:** Bản ngắn `9:16` (`1080×1920`, `58.80 s` · Dự án `vidkit`: [`produce/VP-041_en/`](../../produce/VP-041_en/))
- **Chuẩn tham chiếu:** [`03_STYLE_GUIDE.md` §3.2 & §4.1](../../../../rules/03_STYLE_GUIDE.md#32-chuẩn-kỹ-thuật-âm-thanh--nhịp-nhạckhoảng-lặng-workflow-0608-v3), [`Docs/Resources/Audio/BGM/README.md`](../../../../../../Resources/Audio/BGM/README.md), [`Docs/Resources/Audio/SFX/README.md`](../../../../../../Resources/Audio/SFX/README.md)
- **Độ dài VO thực đo:** **`47.28 s`** (`12/12` tệp `T01..T12`, ElevenLabs `Chuck Miller · eleven_v4`, `0` lỗi giải mã, `max_zcr <= 0.4559`)
- **Ngày lập:** 2026-12-15
- **Trạng thái:** 🟢 Pass (QG-6 · Dùng `100%` kho `BGM / SFX` sẵn có — `0` chi phí tạo nhạc/SFX mới)

---

## 1. Kiến trúc Hòa âm 4 Lớp (`4-Layer Mix`) & Kỷ luật Âm thanh

| Lớp âm thanh | Tài nguyên sử dụng | Cấu hình hòa âm & Giới hạn chuẩn `AMN-13` |
| :--- | :--- | :--- |
| **Lớp 1: Dialogue (Lời dẫn)** | `12` tệp `T01..T12` (`Chuck Miller · eleven_v4`) trong `assets/audio/` | Master kênh chuẩn `-14.0 LUFS` / True Peak `<= -1.5 dBFS` (`vidkit` ducking). Tuyệt đối không nén quá `3:1` và không tăng tốc/lùi nhịp ép lời (`0` *retime*). |
| **Lớp 2: Room Tone (Nền phòng tĩnh)** | `SFX-25` (`room-tone-quiet`, `15.48 s` vòng sạch) | Chạy liên tục suốt **`0.00 – 58.80 s`** ở mức **`-36 dB`** tránh cảm giác rớt tín hiệu kỹ thuật trong các đoạn lặng chuyển tông (`S01`, `S06`, `S09`). |
| **Lớp 3: BGM (Nhạc nền 3 chương gọn)** | `BGM-24` (mở tò mò `0.00–25.00 s`) $\rightarrow$ `BGM-22` (dây trầm Huế `25.80–48.00 s`) $\rightarrow$ `BGM-23` (suy ngẫm kết `48.00–58.80 s`) | Ducking tự động dưới lời `14–21 dB` (`BGM-22` kéo xuống **`-21 dB`** ở đoạn `[NO-HUMOR ZONE]` Huế). Tắt hoàn toàn `BGM-24` tại `25.00 s` trước khi vào `S06` (`25.80 s`), fade out `BGM-23` ở `57.20–58.80 s`. |
| **Lớp 4: Editorial SFX (Điểm nhịp tài liệu)** | `SFX-51`, `SFX-28`, `SFX-04`, `SFX-48`, `SFX-05` (`100%` kho sẵn có) | Mức nhẹ `-16` đến `-22 dB`. **CHỈ điểm nhịp biên tập & lật hồ sơ.** **CẤM TUYỆT ĐỐI** tiếng súng, nổ, xích tăng hay động cơ giả đồng bộ trên clip câm `-an` (`VF-11`, `VF-05`). |

---

## 2. Bảng Tham số Âm thanh chi tiết theo Cảnh (`S01..S11`)

| Shot ID | Timecode | Giọng đọc `Voice` (lịch thực tế `start - end`) | Nhạc nền `BGM` (`below_voice_db`) | Hiệu ứng `SFX` & `Room Tone` | Ghi chú nhịp thở (`Pause / Rest`) & Kỷ luật Tông |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **S01** | `0:00.00 - 0:03.60` | `T01` (`0.60 - 3.48 s` · `2.88 s`) | `BGM-24` (`15 dB`, fade in `0.25 s`) | `SFX-25` (`-36 dB`) + `SFX-51` (`0.05 s`, `-16 dB`) | Mở `0.60 s` hình động câm trước tiếng; `0` tiếng động cơ `VF-11`. |
| **S02** | `0:03.60 - 0:07.10` | `T02` (`3.90 - 6.38 s` · `2.48 s`) | `BGM-24` tiếp diễn (`15 dB`) | `SFX-25` tiếp diễn | Chừa `0.72 s` nhìn rõ 6 nòng trước khi vào `B02`. |
| **S03** | `0:07.10 - 0:12.10` | `T03` (`7.45 - 11.69 s` · `4.24 s`) | `BGM-24` tiếp diễn (`15 dB`) | `SFX-25` tiếp diễn | Nghỉ nhẹ `0.41 s` cuối cảnh khớp ảnh cận nòng súng. |
| **S04** | `0:12.10 - 0:18.20` | `T04` (`12.40 - 17.84 s` · `5.44 s`) | `BGM-24` tiếp diễn (`15 dB`) | `SFX-25` + `SFX-28` (`12.15 s`, `-18 dB`) | Nhấn bằng `SFX-28` (tiếng giấy lật nhẹ) khi bẻ góc *Only problem*. |
| **S05** | `0:18.20 - 0:24.90` | `T05` (`18.55 - 22.55 s`) + `T06` (`22.90 - 24.58 s`) | `BGM-24` fade out `24.20 - 25.00 s` (`0.80 s`) | `SFX-25` + `SFX-04` (`18.50 s`, `-18 dB`) | Tách khoảng ngắt `0.35 s` trước câu hỏi *"So why keep it?"* |
| **S06** | `0:24.90 - 0:30.80` | `T07` (`25.95 - 30.19 s` · `4.24 s`) | `BGM-22` (`21 dB`, fade in `0.70 s` từ `25.80 s`) | `SFX-25` + `SFX-48` (`25.10 s`, `-22 dB`) | **`1.05 s` khoảng chuyển trung tính (`24.90–25.95 s`)** xóa hẳn sắc thái hài trước `[NO-HUMOR ZONE]`. |
| **S07** | `0:30.80 - 0:36.80` | `T08` (`31.15 - 36.35 s` · `5.20 s`) | `BGM-22` trầm ổn (`21 dB`) | `SFX-25` tiếp diễn (`0` SFX chiến sự) | Giữ giọng kể điềm tĩnh suốt cảnh đường phố Huế. |
| **S08** | `0:36.80 - 0:42.30` | `T09` (`37.10 - 41.90 s` · `4.80 s`) | `BGM-22` giữ đều (`21 dB`) | `SFX-25` tiếp diễn | Quy gán `Col. Stanley Hughes` rõ ràng, không hiệu ứng xuyên phá. |
| **S09** | `0:42.30 - 0:48.00` | `T10` (`42.65 - 46.97 s` · `4.32 s`) | `BGM-22` fade out `47.30 - 48.00 s` (`0.70 s`) | `SFX-25` tiếp diễn | **`1.03 s` lặng lời (`46.97–48.00 s`)** sau cụm *heavy crew losses*. |
| **S10** | `0:48.00 - 0:53.00` | `T11` (`48.30 - 52.70 s` · `4.40 s`) | `BGM-23` (`14 dB`, fade in `0.50 s`) | `SFX-25` tiếp diễn | Âm sắc ấm chiêm nghiệm nối tiếp, `0` quay lại cười cợt. |
| **S11** | `0:53.00 - 0:58.80` | `T12` (`53.30 - 56.90 s` · `3.60 s`) | `BGM-23` fade out `57.20 - 58.80 s` (`1.60 s`) | `SFX-25` (`-36 dB`) + `SFX-05` (`53.10 s`, `-16 dB`) | **`1.90 s` đuôi nhạc sạch** cho nút `Related Video` dẫn về `EP-06` bản dài. |
