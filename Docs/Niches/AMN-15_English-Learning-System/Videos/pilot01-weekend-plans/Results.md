# Số đo Hiệu quả Video (Video Performance Results)

- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Ngách:** AMN-15_English-Learning-System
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

## Production Integration Spike — EPIC-042E (`2026-12-05`)

[Ba preview có tiếng](owner-review/epic042e/README.md): Your Turn `15.001 s` (`b59d30ee3d29`), PL `18.378 s` (`ed8dfab3255c`), Notebook/Summary/End `41.583 s` (`0a8f803c6d3e`); `24 fps`, `1920×1080`, âm lượng lần lượt `−14.6/−14.8/−15.0 LUFS`, true peak `−1.5/−1.5/−1.2 dBTP`. Đã xem key plates, mobile sheet và sheet `3 fps`; PDF sáu trang render bằng Poppler, ảnh nhúng khớp RGB `6/6`. Rà độc lập đạt engineering preview, chưa thay HG-2/HG-3 hay KPI-7. Owner art direction accepted; nghe/điện thoại/Studio placement và tập Pilot đầy đủ còn chờ.
