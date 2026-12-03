# CED-01 — Cảnh thử cổng gác 12 giây (v2 — sau D-184)

**Status:** Phase 2 scene proof v2 (`EPIC-032F`); chờ review độc lập `EPIC-032G`. Chưa phải nghiệm thu `QG-6`/`QG-8` toàn tập.

## 1. Những gì đã làm trong v2 (`D-184`)
- **Master Frame (`KF_gate_v002.png`):** dựng lại theo đúng phong cách `CED-01` (nét mực `#252C2B`, bảng màu trầm `DEEP_TEAL` / `SLATE_BLUE` / `PAPER_CREAM` / `WARM_OCHRE` / `RUST_RED`), đồng bằng Nam Bộ phẳng không đồi núi anime, và **tham chiếu trực tiếp vật thật `VA-24b`** (`REF_VA24b_6s.png` mái tôn/gỗ mở hông + hàng rào cọc thẳng; `REF_VA24b_14s.png` bờ đất + chông tre + dây thép gai).
- **Tách lớp & ghép kiểm:** `BG_gate_clean_v002.png` (`2048×1152` RGB) và `FG_berm_stakes_v002.png` (`2048×1152` RGBA, alpha extrema `[0, 255]`, đã khử viền trắng và các hốc kín giữa dây thép gai); `composite_check_v002.png` khớp Master.
- **Giới hạn độ phân giải ghi nhận trung thực:** tool `image-generator` xuất gốc `1376×768`, được scale sạch Lanczos lên `2048×1152` để thử overscan/parallax; trước khi đóng toàn tập (`final` sau `HG-2`) có thể thay bằng ảnh gốc `>= 1920×1080` nếu dùng nguồn/tool 2K ngoài.
- **Tách cảnh `include` (`VK-99`) & nhãn T8 (`source-tag` `panel: false, edge: 0.0`):** `produce/VP-025_vi/scenes.json` trỏ `{"include": "scenes/SC-1.json"}`; nhãn `"Minh họa nghệ thuật · Thử nghiệm CED-01"` hiện gọn cố định từ `0.0s` đến `12.0s` ở góc trên trái, không hộp xám và không mờ ở đầu/cuối.

## 2. Kết quả dựng & kiểm (`2026-11-29`)
- **`video-build --quality sample --workers 4 --json`:** `50.10 s` (`render+encode: 47.57 s`, `h264_nvenc`, `0` lint warnings/errors, `LINT-AI-DISCLOSURE` PASS).
- **Output (`CED01_gate_12s_sample.mp4`):** `1920×1080`, `24 fps`, `288` khung, `12.00 s`.
- **`video-review --niche AMN-13 --json`:** `VI-1/2/3`, `MO-0/10`, `AU-2/4/5` **PASS** (`MO-9` median `0.66`, `p95` `0.80`); `AU-1` `-15.4 LUFS` (`FLAG`, do clip thử chỉ có nhạc nền `BGM-19` nhẹ không lời dẫn).
- **Khung kiểm & contact sheet:** `render_0s.png`, `render_6s.png`, `render_11.9s.png`, `sheet_01.png` (12 khung, mỗi `1s`).
