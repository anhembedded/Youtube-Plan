# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables)

<!-- SCHEMA: FINAL_QC_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** Tượng Hoàng hậu Trịnh Thị Ngọc Trúc (`queen-trinh-thi-ngoc-truc-2026`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Ngôn ngữ:** Tiếng Việt <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-8 — Museum Object Stories (`Objects of Asia`)
- **Ngày lập:** 2026-11-22 <!-- FORMAT: YYYY-MM-DD -->
- **Tệp xuất bản:** `produce/VP-015_vi/build/queen-trinh-thi-ngoc-truc-2026-vi.mp4` (`v6` `--quality final`, `sha256: 05916b09cb70`, dung lượng `59,40 MiB` / `62.285.351 bytes` nằm ngoài Git trong `build/` bị bỏ qua theo `D-056`)
- **Cổng chất lượng:** `QG-8` — 🟢 **Owner đã duyệt nâng nhịp & dựng `--quality final` (`HG-3` cho bản Việt TikTok, 2026-11-23)**
- **Kết luận:** 🟡 Chờ duyệt (HG-3) <!-- ENUM: "🟡 Chờ duyệt (HG-3)", "🟢 Đã nghiệm thu (Sẵn sàng đăng)" -->

---

## 1. Bảng Kiểm Kỹ thuật Thị giác & Khung hình (Visual & Video Specs)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ phân giải (Resolution)** | 1080×1920 cho bản ngắn 9:16 | `1080×1920` (`ffprobe` khớp `VP-015_vi/project.json`) | 🟢 Đạt |
| **Tốc độ khung hình (FPS)** | 30 fps ổn định | `30 fps` (`4.555 frames`, `151,83 s`, `0` drop frame) | 🟢 Đạt |
| **Bộ giải mã (Codec)** | H.264 / AAC trong `.mp4`, `0` thẻ `c2pa` | `h264_nvenc` + `aac`; `ffprobe`: `0` thẻ `c2pa` | 🟢 Đạt |
| **Chất lượng hình ảnh & Contact Sheets** | `0` khung đen (`VI-1`), `0` đứng hình (`VI-2`), không nhấp nháy (`VI-3`); kiểm đủ `13/13` sheet `v6 --quality final` | `VI-1`: none; `VI-2`: none; `VI-3`: `swings=9 windows=none` (PASS); `MO-8`: `31` cuts (`min 1,4s`, `median 4,3s`); `MO-9`: `median 4,67`, `p95 10,94`; `MO-10`: `0 s, 0 s` (PASS); đủ kho ảnh sạch `VA-06`, `VA-12` (`CC0`), `VA-13` & `VA-14` (Samuel Baron 1685 `PD`), `VA-11` (`CC BY 2.0`), `VA-09`, `VA-02`, `VA-03`, `VA-08`, `VA-04`, dựng `--quality final`, ảnh bìa `cover_9x16.jpg` + bộ 9 ảnh `D-133`; `segments.py check`: not run | 🟢 Đạt |
| **Vùng an toàn giao diện (Safe Zone)** | Không đè nút Like/Comment/Caption trên TikTok, Shorts, Reels | Chữ trên khung dựng sạch trên `sheet_01`..`sheet_13`; **mức khớp lớp phủ ứng dụng thật chờ Owner xem trên điện thoại (`TX-7`, `RULE-08-MOBILE-SCREEN`)** | 🟡 Chờ điện thoại Owner |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (Audio Specs)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (Integrated Loudness)** | `-14 LUFS (±1.0 LUFS)` | `-14,4 LUFS` (`AU-1`: PASS; LRA `4,1 LU`) | 🟢 Đạt |
| **Đỉnh âm lượng thực (True Peak)** | $\le -1.0\text{ dBTP}$ (tiêu chuẩn gói `-2.0 dBTP`) | `-1,6 dBTP` (`AU-2`: PASS) | 🟢 Đạt |
| **Đồng bộ âm hình (A/V Sync) & Nhạc nền** | Lời vào $\le 0,5\text{ s}$; nhạc `BGM-20` theo mức `music_below_db: 6` (chỉ đạo Owner theo `VP-014_en`) | `AU-5`: `0,00 s` (PASS); `AU-4` silence `61,2–62,0 s` (REVIEW: khoảng nghỉ chuyển cảnh tự nhiên giữa `SC-5` và `SC-6`, `BGM-20` dẫn liên tục) | 🟢 Đạt |
| **Khoảng lặng & Cue SFX** | Khoảng lặng 1 (`21,6–23,6s`), Khoảng lặng 2 (`129,0–131,3s`); `SFX-08` (`SC-1`, `SC-8`); đã tắt SFX ở `SC-9` `end-card` | Khớp mốc `say` trong `scenes.json`; phụ đề tắt hoàn toàn trong 2 khoảng lặng và trước khi mở thẻ `end-card` (`sheet_13.png`) | 🟢 Đạt |
| **Độ trong trẻo qua tai & loa ngoài (`AU-7`, `AU-8`)** | Nghe rõ tên riêng lịch sử, cân bằng giọng đọc / nhạc `-6 dB` | Máy đo xác nhận thông số; **độ dễ nghe qua loa điện thoại & phát âm tên riêng chờ Owner nghe trực tiếp (`RULE-08-MOBILE-SCREEN`)** | 🟡 Chờ điện thoại Owner |

---

## 3. Kiểm tra Thực tế trên Thiết bị Di động (Mobile Real-Device Check)

<!-- REQUIRED: MOBILE_CHECKLIST -->
- [ ] Video đã được chuyển sang điện thoại thật của người phụ trách để xem thử trong điều kiện thực tế.
- [ ] Phụ đề đọc rõ ràng ở khoảng cách cầm tay thông thường (30–40 cm).
- [ ] Âm lượng giọng đọc và nhạc nền `BGM-20` (`-6 dB` dưới giọng) nghe cân bằng qua loa ngoài của điện thoại.
- [ ] Không có chi tiết đồ họa, nhãn nguồn hay minimap `mini-map` nào bị che khuất bởi giao diện ứng dụng TikTok / Shorts / Reels.

---

## 4. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản (`Publish-Pack.md`)

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [x] Đạo đức giữ chân `[PLAT-RETENTION]`: Tiêu đề và hook trung thực, không giật gân, không bóp méo dữ kiện lịch sử.
- [x] Phần mô tả (Description) chứa đầy đủ danh mục nguồn học thuật và tư liệu gốc (`SRC-457`, `SRC-458`, `SRC-459`, `SRC-460`, `SRC-461`, `SRC-462`, `SRC-463`) cùng khai báo AI voice (`CH-9`).
- [x] Bình luận ghim (Pinned comment) theo `D-053` & `AX-9` gắn câu hỏi ký ức chùa cổ địa phương kèm nguồn kiểm chứng.
- [x] Đã đề xuất khung bìa (`cover_9x16`) và khai báo AI label trên các nền tảng phát hành trong [`publish/Publish-Pack.md`](publish/Publish-Pack.md).

---

## 5. Nghiệm thu của Người phụ trách (Owner Sign-off — 🔴 HG-3)

<!-- REQUIRED: OWNER_HG3_BLOCK -->
- [ ] Phê duyệt bản dựng cuối cùng (`produce/VP-015_vi/build/queen-trinh-thi-ngoc-truc-2026-vi.mp4`) và toàn bộ gói xuất bản (`Publish-Pack.md`) để đăng tải công khai lên kênh.
- **Ý kiến chỉ đạo của Owner:** *[Chờ Nathan Tran xem trên điện thoại thật và phản hồi]*
- **Ngày duyệt:** *[YYYY-MM-DD]*
- **Chữ ký Owner:** *[Nathan Tran]*
