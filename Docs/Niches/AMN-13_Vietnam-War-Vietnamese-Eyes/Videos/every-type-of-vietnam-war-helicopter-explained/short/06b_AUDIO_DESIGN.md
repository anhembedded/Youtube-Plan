# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design & Soundscape — Bản ngắn 9:16)

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Before the Huey: Vietnam's Flying Banana *(slug thư mục: `every-type-of-vietnam-war-helicopter-explained`)*
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Âm thanh (`ACTIVE_AUDIO_PROFILE`):** `Profile A: Short 9:16` · Historical Aviation Adventure Documentary (`Chuck Miller`, 165 WPM, 0 âm gốc chiến trường, 0 tiếng động cơ/súng giả)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-6` (đồng hành cùng `short/06_VISUAL_STORYBOARD.md`)
- **Trạng thái:** 🟢 Pass (QG-6) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->
- **ARTIFACT_VERSION:** `1.3` · Đồng bộ `short/06_VISUAL_STORYBOARD v1.8` & `short/en/05 + 05b v1.2` (`106` từ ≈ `38.5 s` @ `165 WPM`; giữ nguyên `Chuck Miller / Eleven v4`, tách Audition C `[chuckles]` riêng ở `05b §5b`), đã **audition trực tiếp `BGM-23` (`90.0s` — đạt, phủ gọn toàn Short không lặp)**, kiểm `check_stock.py` (`exit 0`), và khóa **Natural Runtime** (khớp sát voice take thật của `Chuck Miller`, không kéo nhạc/ảnh cho đủ `56 s`). Trình [`EP03_short_moving_preview.mp4`](preview/EP03_short_moving_preview.mp4) tại `HG-2`.

---

## 1. Ý đồ Nghe và Diễn tiến Âm thanh

- Một bản nhạc liền mạch `BGM-23` Curious Historical Adventure (`90.0s`, marimba/pizzicato tò mò + dây thoáng ở `~18s` — **đạt audition**, đủ phủ trọn Short một lần không lặp). `106` từ @165 WPM ≈ `38.5 s` theo script `v1.2` (`5/7` câu cập nhật wording, Audition C `T01` `[chuckles]` tách riêng ở `05b §5b`); chưa có take thật. **`56 s` chỉ là mốc trần tham khảo — tại Tầng 8 căn thời lượng hoàn toàn theo take thật của `Chuck Miller` + tail gọn (`~3–4 s`) ở `S10`, không kéo dài ảnh, nhạc hoặc chèn SFX để giữ đủ `56 s`.** Giữ nguyên 100% voice configuration (`05b v1.2`).
- S01–S03: hình H-21 liền mạch, VO vào ~0.5s, nhạc không lấn Flying Banana. S04–S05: nhạc ổn định, mốc lịch sử và rotor rõ. S06–S07: đổi màu nhạc nhẹ vào từ turbine, không fake motor. S08: chốt câu chuyện H-21. S09: mở rộng thế giới trực thăng, không tiếng shutter. S10: end card, im thoại, fade sạch.
- Chỉ dùng âm thanh kho đã đạt audition; giữ nguyên quy định tắt âm gốc toàn bộ `VF-03/04/01` ở `S07/S09/S10`. Không mô phỏng tiếng chiến trường. SFX là âm thiết kế, không tư liệu.

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- Chuck Miller (Eleven v4), giữ nguyên cấu hình 05b v1.2; mục tiêu -15.5 LUFS trên vùng thoại, peak ≤ -1.5 dBTP. Kiểm phát âm Saigon, Shawnees, Huey; đọc tự nhiên, không retime. Duck BGM khoảng -9 dB tương đối (attack 60ms/release 350ms là điểm khởi đầu), automation tay nếu nghe tốt hơn; không pumping.

### Lớp 2: Nhạc nền, độ liền mạch và điểm chuyển (BGM Track & Reset Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Khung thời gian / Chặng | Phân đoạn hoặc Beat | Mã & Tên bản nhạc (`BGM-nn` trong kho) | Vai trò kể chuyện | Mức âm khi không VO | Mức giảm khi có VO (dB tương đối) | Chuyển nhạc (`Transition / Reset`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| `0:00–cắt hết S10` *(theo take thật, trần `~56 s`)* | B01–B05 / S01–S10 | BGM-23 Curious Historical Adventure (`90.0s`) | **Đạt audition** — một mạch tò mò → phát hiện → payoff | -18 dBFS tham chiếu | -9 dB, điều chỉnh theo take | Nhạc vào 0:00; mở sáng ở S07 theo T05; fade tự nhiên 2–3s hết S10 |

Không ép đoạn nhạc 56s nếu cadence không hợp. dBFS là điểm xuất phát gain/meter, không thay cho LUFS; nghe mono/loa điện thoại.

### Lớp 3: Âm thanh Môi trường & Room Tone (Ambience / Room Tone Bed)
<!-- REQUIRED: AMBIENCE_TABLE -->
| Khung thời gian | Không gian âm thanh | Mã / Tệp âm thanh nguồn | Mức âm lượng | Vai trò kỹ thuật |
| :---: | :--- | :--- | :---: | :--- |
| Khoảng nối VO nếu thực sự cần | Room tone phòng thu | SFX-25_room-tone-quiet.mp3 | -38 dBFS RMS tham chiếu | Không phủ liên tục; bỏ nếu không đóng góp, fade cùng nhạc cuối |

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (SFX Cues — Kiểm bằng `check_stock.py`)
<!-- REQUIRED: SFX_TABLE -->
| Thời điểm / Cụm từ neo | Khớp Shot (`Sxx`) | Mã & Tên hiệu ứng (`SFX-nn`) | Tệp nguồn trong kho (`Docs/Resources/Audio/SFX/`) | Chức năng và nguồn gốc |
| :---: | :---: | :--- | :--- | :--- |
| T02 / Dec 1961 (khoảng 0:08) | S04 | SFX-04 Tick Card (optional) | SFX-04_tick-card.mp3 | Một tick nếu cần định hướng, -27 dBFS tham chiếu |
| T05 / turbine (khoảng 0:28) | S07 | SFX-48 Focus Breath (optional) | SFX-48_focus-breath.mp3 | Chỉ dùng nếu nhạc không tự chuyển được; không che chữ, không giả động cơ |

SFX-51 bỏ khỏi S08/S09; không tick ở S05, không SFX ở S10. Căn vào câu thật, không đóng đinh timestamps cũ. Mặc định thử bản chỉ VO+BGM trước, sau đó A/B optional SFX bằng tai.

### 2b. Danh mục Âm thanh Cần Tạo Mới (`Sounds to Create`)
| Mã dự kiến | Shot (`Sxx`) | Độ dài (giây) | Mô tả / Prompt chi tiết để tạo mới | Trạng thái |
| :---: | :---: | :---: | :--- | :---: |
| TBD — short aviation edit | S01–S10 | 56s tham chiếu | Original instrumental warm historical discovery, light pulse, understated playful curiosity, open cadence near turbine reveal, gentle ending; no vocals, no war or aircraft sound imitation. Chỉ tạo nếu BGM-23 không đạt audition. | CONDITIONAL — chưa tạo |

Báo cáo gốc nói kho đủ và check_stock.py exit 0; chưa xác minh độc lập.

---

## 3. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications — `RULE-06-AUDIO-STANDARD`)
<!-- REQUIRED: MASTERING_SPECS_TABLE -->
| Kênh | Kế hoạch và đơn vị | Kiểm tra cần làm | Kết quả đo/nghe nếu có |
| :--- | :--- | :--- | :--- |
| VO | -15.5 LUFS vùng thoại, ≤ -1.5 dBTP | Nghe 1x trên loa điện thoại, tên riêng, không nén gắt | PENDING |
| Nhạc & SFX | BGM -18 dBFS tham chiếu, duck khoảng -9 dB tương đối, SFX tùy chọn | Không pumping, không cắt gắt, fade tự nhiên cuối tail | PENDING |
| Tổng thể xuất bản | -14.0 LUFS integrated ±1 LUFS; ≤ -1.0 dBTP (mục tiêu nội bộ) | Đo ebur128/true peak trên file thật, ghi 08_FINAL_QC.md | PENDING |

## 4. Revalidation handoff
- Đã hoàn tất audition `BGM-23` (`90.0s`), cập nhật `short/06 v1.8`, xác nhận `EP03_short_moving_preview.mp4` (phụ đề safe zone `y <= 1340 px`, Natural Runtime căn sát nhịp nói) và `check_stock.py`. Thu giọng `Chuck Miller` giữ nguyên thông số `05b v1.2` tại Tầng 8 sau khi Owner duyệt **`HG-2`**.
