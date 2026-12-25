# EPIC-054H–J — Benchmark 3 profile, kết quả Test150 tổng hợp và kiểm tra mắt/tai

> **Phạm vi:** Dữ liệu đo được chạy trên máy owner (`CvCubicSampler`, `h264_nvenc`) bằng fixture tượng trưng `VP-901_fixture-*` (`10 s`) và `VP-902_synthetic-test150` (`150 s`). Chưa phải nghiệm thu phim thật *Làm Đĩ* (`TEST150` Drive assets và `DIAGNOSIS-AND-FIX-TEST150.md` gốc chưa có cục bộ).

## 1. Benchmark 3 profile (`EPIC-054H`)

| Profile | Số frame | Thời gian render | ms / frame | fps ước lượng | Tổng `video-build` | Trạng thái |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `854×480 @ 10 fps` (`build-480.json`) | `100` | `5.0 s` | `50 ms` | `20.0 fps` | `6.11 s` | `ok` |
| `1280×720 @ 15 fps` (`build-720.json`) | `150` | `13.3 s` | `89 ms` | `11.3 fps` | `14.47 s` | `ok` |
| `1920×1080 @ 24 fps` (`build-1080.json`) | `240` | `45.8 s` | `191 ms` | `5.2 fps` | `47.36 s` | `ok` |
| `Test150` `854×480 @ 10 fps` (`build-test150.json`) | `1.500` | `63.4 s` | `42 ms` | `23.7 fps` | `71.98 s` | `ok` (`DL-1/2/3 PASS`) |

## 2. Âm thanh `video-sound --stems` trên `VP-902_synthetic-test150` (`BUG-AUD-01`)

| Chỉ số | Giá trị đo thật | Đích | Kết luận |
| :--- | ---: | :--- | :--- |
| Integrated LUFS | `−14.0 LUFS` | `≈ −14 LUFS` | **PASS** |
| True peak | `−2.0 dBTP` | `≤ −1.0 dBTP` | **PASS** (đã thêm `alimiter ≤ −1.5 dBTP` sau `aresample`) |
| LRA | `6.5 LU` | Báo cáo đầy đủ | **PASS** |
| Cửa sổ thoại | `42` cửa sổ (`voice_lufs: −13.7`, `bgm_mean_db: −54.3`, `voice_over_bgm_db: 37.4 dB`) | Thoại nổi rõ trên nền | **PASS** (cần kiểm nghe thật trên loa điện thoại) |

## 3. Kiểm mắt & bộ layer (`BUG-25D-01`, `BUG-FX-01`, `BUG-QC-01`)

- **`contact-sheet.png`** (trích từ `VP-902_synthetic-test150`): không có frame đen; 3 cảnh depth (`hook` ấm, `rain` xanh mưa, `wedding` hổ phách) đều hiển thị rõ background + subject + foreground occluder + hạt bokeh/mưa; chuyển cảnh dissolve sạch.
- **`layer-sheet.png`** (`tools/vidkit/examples/epic054/make_layers.py`): đủ 6 cột `master | bg | subject | subject-checker | fg | fg-checker`, alpha trong suốt đúng trên cả nền tối lẫn checkerboard.

## 4. Hạng mục còn mở trước khi nghiệm thu phim thật

1. Cấp lại media Drive (`IMG-*`, `END-*`) và file `DIAGNOSIS-AND-FIX-TEST150.md` nếu muốn chạy lại đúng `TEST150` của *Làm Đĩ*.
2. Owner kiểm nghe thật trên loa điện thoại ở các đoạn hook/mưa/cưới/epilogue.
3. Chưa push/merge nhánh ngoài chỉ đạo owner.
