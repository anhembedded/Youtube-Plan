# Số đo Hiệu quả Video (Video Performance Results)

- **Video:** Every Type of Vietnam War Helicopter Explained (`every-type-of-vietnam-war-helicopter-explained`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày phát hành đầu tiên:** [YYYY-MM-DD]
- **Tập hợp bản dựng:** `long/en`, `long/vi`, `short/en`, `short/vi`

---

## 1. Danh mục Liên kết Xuất bản Công khai (Public URLs)

| Định dạng & Ngôn ngữ | Nền tảng phát hành | Ngày đăng | URL công khai | Ghi chú xuất bản |
| :--- | :--- | :---: | :--- | :--- |
| **Bản dài 16:9 (EN)** | YouTube Main | [YYYY-MM-DD] | [URL] | Kênh chính thức quốc tế |
| **Bản dài 16:9 (VI)** | YouTube Vietnam | [YYYY-MM-DD] | [URL] | Kênh tiếng Việt |
| **Bản ngắn 9:16 (EN)** | YouTube Shorts | [YYYY-MM-DD] | [URL] | Shorts quốc tế |
| **Bản ngắn 9:16 (VI)** | YouTube Shorts | [YYYY-MM-DD] | [URL] | Shorts tiếng Việt |
| **Bản ngắn 9:16 (VI/EN)**| Facebook Reels | [YYYY-MM-DD] | [URL] | Fanpage cộng đồng |

---

## 2. Số đo Hiệu quả theo Từng Biến thể (Variant Analytics Snapshots)

### 2.1 Bản dài 16:9 — Tiếng Anh (`long/en`)
| Cột mốc | Ngày ghi nhận | Lượt xem (Views) | Giữ chân 30s (%) | Xem hết (%) | CTR (%) | Lượt bình luận | Lượt chia sẻ | Giờ xem |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **24h đầu** | [Ngày] | — | — | — | — | — | — | — |
| **7 ngày** | [Ngày] | — | — | — | — | — | — | — |
| **30 ngày** | [Ngày] | — | — | — | — | — | — | — |

### 2.2 Bản dài 16:9 — Tiếng Việt (`long/vi`)
| Cột mốc | Ngày ghi nhận | Lượt xem (Views) | Giữ chân 30s (%) | Xem hết (%) | CTR (%) | Lượt bình luận | Lượt chia sẻ | Giờ xem |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **24h đầu** | [Ngày] | — | — | — | — | — | — | — |
| **7 ngày** | [Ngày] | — | — | — | — | — | — | — |
| **30 ngày** | [Ngày] | — | — | — | — | — | — | — |

### 2.3 Bản ngắn 9:16 — Tiếng Anh (`short/en`)
| Cột mốc | Ngày ghi nhận | Lượt xem (Views) | Giữ chân 3s (%) | Xem hết (%) | Tỉ lệ xem/bỏ qua (Viewed vs Swiped) | Bình luận | Chia sẻ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **24h đầu** | [Ngày] | — | — | — | — | — | — |
| **7 ngày** | [Ngày] | — | — | — | — | — | — |
| **30 ngày** | [Ngày] | — | — | — | — | — | — |

### 2.4 Bản ngắn 9:16 — Tiếng Việt (`short/vi`)
| Cột mốc | Ngày ghi nhận | Lượt xem (Views) | Giữ chân 3s (%) | Xem hết (%) | Tỉ lệ xem/bỏ qua (Viewed vs Swiped) | Bình luận | Chia sẻ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **24h đầu** | [Ngày] | — | — | — | — | — | — |
| **7 ngày** | [Ngày] | — | — | — | — | — | — |
| **30 ngày** | [Ngày] | — | — | — | — | — | — |

---

## 3. Đánh giá & Rút kinh nghiệm (Post-Mortem Insights)

- **So sánh hiệu quả giữa các biến thể:** [Bản ngôn ngữ nào hoặc định dạng nào giữ chân người xem tốt hơn? Tại sao?]
- **Điểm rơi giữ chân (Retention Drop-off Analysis):** [Đoạn nào trong timeline có tỉ lệ thoát cao nhất? Cơ chế do đâu: nhịp chậm, hình minh họa nhàm chán hay câu chữ trúc trắc?]
- **Bài học cho tập tiếp theo:** [Kinh nghiệm cụ thể ghi nhận vào Sổ quyết định cấp ngách]

---

## 4. Nhật ký Kiểm bản dựng (`review-video` / `QG-8`)

| Ngày | Biến thể / Mã `VP` | Tệp bản dựng (`.mkv`) & `sha256_12` | Thời lượng | Độ to (`AU-1` / `AU-2`) | Lỗi / Cảnh báo (`FLAG`) | Trạng thái |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| 2026-12-14 | `short/en` (`VP-044_short_en`) | [`before-the-huey-vietnams-flying-banana-short.mkv`](produce/VP-044_short_en/build/before-the-huey-vietnams-flying-banana-short.mkv) (`7348dee9e471`, `5.41 MiB`) | `52.70 s` (`1581` fr) | `-14.6 LUFS` / `-1.6 dBTP` | `0` FLAG (`MO-10: 23s, 6s` & `DL-4/5`, `VO-1` `REVIEW`; đã sửa bản đồ `S04` Mercator `1:1` & phóng chữ chuẩn di động; `ENV-3 raqm` không ảnh hưởng `EN`) | 🟢 PASS HG-3 (Sẵn sàng đăng) |
| 2026-12-15 | `long/en` (`VP-045_en` final cũ) | [`the-helicopters-of-the-vietnam-war-explained.mkv`](produce/VP-045_en/build/the-helicopters-of-the-vietnam-war-explained.mkv) (`eab6fffbd2ce`, `86.27 MiB`) | `464.32 s` (`13929` fr) | `-14.6 LUFS` / `-1.1 dBTP` | `0` FLAG (`AU-4`, `MO-10: 23s, 10s`, `TX-1/2`, `DL-4/5`, `VO-1` `REVIEW`; Owner yêu cầu sửa toàn cảnh khí tài & chia 3 màn mở đầu) | 🟡 Sửa lại khung hình |
| 2026-12-15 | `long/en` (`VP-045_en` final `BP-07`) | [`the-helicopters-of-the-vietnam-war-explained.mkv`](produce/VP-045_en/build/the-helicopters-of-the-vietnam-war-explained.mkv) (`b78d7370d5ee`, `78.93 MiB` `1080p` final) | `464.32 s` (`13929` fr) | `-14.6 LUFS` / `-1.1 dBTP` | `0` FLAG (`VI-1..3 PASS`, `DL-1..3 PASS`; `S01` 3-màn tiến dần `VF-07`, toàn cảnh `16` cảnh `BP-07`, `alpha_composite` sạch `VA-24`, `build-manifest.json` đã khóa) | 🟡 Bản cũ trước `v1.3` |
| 2026-12-15 | `long/en` (`VP-045_en` final `v1.3`) | [`the-helicopters-of-the-vietnam-war-explained.mkv`](produce/VP-045_en/build/the-helicopters-of-the-vietnam-war-explained.mkv) (`9ec20332b818`, `80.79 MiB` `1080p` final) | `457.33 s` (`13720` fr) | `-14.7 LUFS` / `-1.2 dBTP` | `0` FLAG (`VI-1..3 PASS`, `video-check complete`, `min_SNR=11.1 dB`; `v1.3` + `T47/T51 Take 3 [solemnly]`, `S05/S09` 50/50 + `VF-11..17`, `S14a`, `S19 VF-07`) | 🟡 Chờ Owner kiểm HG-3 |
