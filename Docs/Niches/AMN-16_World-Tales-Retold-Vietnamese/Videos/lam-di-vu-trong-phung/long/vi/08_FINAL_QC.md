# 08 — Biên bản Kiểm định Chất lượng · *Làm Đĩ* (`VP-907_vi`, `AMN-16`)

> **Cập nhật:** `2027-01-01` · **Nguồn thiết kế âm thanh:** [06b_AUDIO_DESIGN.md](06b_AUDIO_DESIGN.md) · **Quyết định liên quan:** [D-252](../../../../../../Decisions/D-252_amn16-series-packaging-and-literary-cinema-standards.md) · **Tập Mũi Nhọn #1:** [SERIES_EP01_SC03.md](SERIES_EP01_SC03.md)

## 1. Tổng hợp kết quả kiểm định đã `PASS`

| Hạng mục | Phiên bản / mốc commit | Kết luận | Số đo chính đã xác minh |
| :--- | :--- | :---: | :--- |
| Bộ trộn `stem-v3` & cấu hình `pack.json` | `pack.json` (`9ec96936`) + code review độc lập | **PASS** | `sidechaincompress` `0.06 / 1.8 / 30 ms / 600 ms`, `POCKET_EQ_BGM −1.5 dB`, `bed_below_db: [0, 30]`, `lint.bed_db_range: [10, 16]`. |
| Luật & hướng dẫn đạo diễn âm thanh tầng nhận thức | `9ec96936` (`5` tệp rule/hướng dẫn) | **PASS** | Đồng bộ `audio-director`, `video-qa`, `rubric`, `cinematic-presentation §5`. |
| Sửa lỗi nhiễu trắng `SC-14` (trần tăng gain `SFX`) | `7d38c4cb` + `SFX-88_warm` + giới hạn `BGM-48` | **PASS** | Mức hiệu ứng `E_effects` `[6275–6360 s]` giảm **`−34.9 → −40.4 LUFS`** (`9.6 LU` dưới `BGM-48`). |
| Full Score `Option C` (`BGM-47..56`) & `Epilogue v3` | `9ec96936` | **PASS** | Độ phủ nhạc `27.5% → 67.3%`; độc quyền `BGM-45` giảm `38.9% → 1.9%`; `Epilogue 0–50 s`: `−25.7 → −13.9 LUFS` (hết đường nối lặp `BGM-39`). |
| Thẩm mỹ chữ điện ảnh `PRO-026` (`FX-22` & `FX-29`) | `582260cd` + áp `8/8` lớp phủ (`SC-01` & `Epilogue v3`) | **PASS** | Round 3: `0` lỗi chặn / `0` lỗi cao; `SC-01` nền đen sạch (`max=4 / median=4.0`); `Epilogue` `7/7` frame sạch. |
| Toàn bộ audio mix phim đầy đủ (`full_mix.wav`) | `stem-v3 + 7d38c4cb + Option C` (`1,435,321,678 B`) | **PASS** | **`I = −14.1 LUFS`**, **`LRA = 3.4 LU`**, **`TP = −2.5 dBFS`**, `0` clip. |
| Xuất `22/22` video MKV rời để chủ kênh tự chia tập | `VP-907_scenes_review/` (`INDEX.md`) | **PASS** | `2:04:36` (`7475.62 s`), `1,073.40 MiB`, `854×480 @ 10 fps`, `bt709/bt709/bt709 tv`, `I −14.9…−13.5 LUFS`, `TP −2.3…−1.1 dBFS`, lệch tiếng–hình tối đa `0.090 s`, `0` khung đen mở đầu. *(Đã remux riêng `07_SC-06.mkv` sau khi phát hiện overshoot AAC `+0.7 dBFS → −2.3 dBFS`.)* |
| **Tập Mũi Nhọn #1 (`EP01` — `SC-03`, bản cuối `v3`)** | `EP01_SC03_QuanTrangBiGoiLaDi_v3_music_plus2dB_1080p.mkv` (`sha256_12: 72788a036165`, **`BGM-57` + `BGM-47` + `SCR-04` living cinema + `+2.0 dB` nhạc**) | **PASS (chủ kênh chốt `v3`)** | `150.77 MiB`, `280.231 s`, `1920×1080 @ 24 fps`, `bt709`, **`I = −14.0 LUFS`**, **`LRA = 5.1 LU`**, **`TP = −1.7 dBFS`**, `0` clip, `0.023 s` drift, `0` click/pop. Bitstream video & phụ đề khớp 100% SHA-256 bản `v2` (`5f7ae63d2638`); giữ nguyên `2` lưu ý nhẹ phụ đề mềm (`F-EP01-01/02`). |

## 2. Chi tiết kiểm tra `22` MKV rời theo cảnh

*Bảng đầy đủ nằm trong `VP-907_scenes_review/INDEX.md` (ngoài git):* `01_SC-01.mkv` (`04:09`, `-13.9 LUFS`) đến `22_Epilogue.mkv` (`01:00`, `-14.0 LUFS`); cảnh `SC-03` được chọn làm Tập Mũi Nhọn #1 (`03_SC-03.mkv`: `08:47–13:01`, `04:14`, `92` cue phụ đề, `-13.5 LUFS`, `TP -2.1 dBFS`).

## 3. Lỗi nhẹ (`mức nhẹ`, không chặn duyệt cảnh) còn tồn trước xuất bản `1080p` toàn bộ

- `474` dòng phụ đề SRT dài `> 42` ký tự cần tách gọn trước bản `final 1080p`.
- `SC-10`: `06_sc10_racetrack.png` (`t=120 s` đoạn `sc10_13`) có vết sẫm nhỏ sau tai/tóc Tân — kiểm ảnh gốc khi sửa `SC-10`.
- `SC08-KF12a`: đuôi easing hơi dài.
- `END-04/06/08`: đối chiếu thêm chi tiết đạo cụ (`sổ nợ` / `nhẫn + hoa héo` / `tay vịn`) so với mô tả `06 §4`.
- `END-09`: dấu ngoặc kép `”` nằm sát mép tay áo sáng (vẫn đọc rõ).
- `SC-12`: đoạn `270.9 s` có `M−D = −17.6 dB` do chủ ý giữ vùng lặng.
- `10` cue cũ `SC-01..09` vượt `20 CPS` và `36` cảnh báo `LINT-VOICE-TAIL` cũ.
- `SC-14` (`F-P26-02`): tỷ trọng dải `> 2 kHz` hơi cao hơn tương đối dù năng lượng cao tần tuyệt đối đã giảm `~5.5 dB`.

## 4. Hạng mục đang chờ

- [x] **Tập Mũi Nhọn #1 (`EP01` — `SC-03`):** hoàn tất `BGM-57` Gen Z + `BGM-47` + `SCR-04` living cinema (`v2` `PASS WITH P2`) + nâng nhạc `+2.0 dB` (`v3` `72788a036165`); chủ kênh chốt `v3` (*"chôt,"*, `2027-01-01`).
- [ ] **Chốt tiêu đề/thumbnail công khai & tải lên YouTube** cho `EP01` (lưu ý từ **"đĩ"** với phân phối YouTube; đặt nút End Screen theo `GUIDE_v2`).
- [ ] **Nghe kiểm riêng** các đoạn `BGM-47..56` mới cho toàn phim dài.
- [ ] **Quyết định cắt các tập tiếp theo** (`EP02+`) từ `22` MKV rời do chủ kênh thực hiện theo cảm xúc.
