# Số đo Hiệu quả Video (Video Performance Results)

- **Video:** Tượng Hoàng hậu Trịnh Thị Ngọc Trúc (Queen Trịnh Thị Ngọc Trúc) (`queen-trinh-thi-ngoc-truc-2026`)
- **Ngách:** AMN-8_Museum-Object-Stories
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

## 4. Kiểm bản dựng (`review-video` / `QG-8`)

| Dự án & Bản | Phiên bản & `sha256` | Ngày kiểm | Kết luận | Lỗi phát hiện | Thông số đo (`ffprobe` / `video-review`) |
| :--- | :--- | :---: | :--- | :---: | :--- |
| **`VP-015_vi`** (`short/vi`) | `v6` (`--quality final`) · `05916b09cb70` (`59,40 MiB` ngoài Git `D-056`) | 2026-11-23 | **Sẵn sàng đăng TikTok (`D-048`) + bộ 9 ảnh (`D-133`)** | `0` chặn · `0` cần sửa · `1` nhỏ (`TE-4` `bt709` primaries/trc từ `h264_nvenc`; bổ sung `VA-13`, `VA-14` 1685 `PD` vào `1:03–1:17`) | `1080×1920`, `30 fps`, `151,83 s`, `-14,4 LUFS`, `-1,6 dBTP`, `31` cuts (`median 4,3s`, `MO-9 median 4,67`, `MO-10: 0s`), `0` thẻ `c2pa`, đã chạy `prepublish.py` + làm `cover_9x16.jpg` + `VA-15` ([`08_FINAL_QC.md`](short/vi/08_FINAL_QC.md)) |
