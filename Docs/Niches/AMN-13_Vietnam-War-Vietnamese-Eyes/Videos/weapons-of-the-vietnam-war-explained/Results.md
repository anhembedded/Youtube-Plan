# Số đo Hiệu quả Video (Video Performance Results)

- **Video:** The Weapons of the Vietnam War Explained (`weapons-of-the-vietnam-war-explained`)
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

## 4. Nhật ký Nghiệm thu Bản dựng (`validate-production` / Cut Review)

| Ngày | Biến thể | Mã dự án / Tệp xuất | Thông số đo (`sha256_12`) | Kết quả kiểm | Trạng thái cổng |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 2026-12-14 | `long/en` (`16:9`) | [`VP-039_en`](produce/VP-039_en/project.json) $\rightarrow$ `weapons-of-the-vietnam-war-explained.mkv` + `.srt` | `539.77 s` (`09:00`), `1920×1080 @ 30 fps`, `109.30 MiB`, `-14.7 LUFS`, `-1.4 dBTP`, `0` C2PA, `137` cue SRT (`b999462d2633` / `7dda2779e4d8`) | `0` FLAG (`--workers 3 --scene-cache on`, `h264_qsv`); đã tích hợp `T15`/`T19` `[slight firmly]` mới, `S01`/`S14` trọn khung, `S54` `0%` zoom, `3 s` nghỉ mỗi chapter; xem [`08_FINAL_QC.md`](long/en/08_FINAL_QC.md) | Bản cũ trước nền video 75% |
| 2026-12-14 | `long/en` (`16:9`) | [`VP-039_en`](produce/VP-039_en/project.json) $\rightarrow$ `weapons-of-the-vietnam-war-explained.mkv` + `.srt` | `539.77 s` (`09:00`), `1920×1080 @ 30 fps`, `186.60 MiB`, `-14.7 LUFS`, `-1.6 dBTP`, `0` C2PA, `137` cue SRT (`fa144418668b` / `7dda2779e4d8`) | `0` FLAG (`--workers 5 --scene-cache on`, `h264_nvenc`); hoàn tất PC build với `24` phân cảnh nền video 75% + UI Strategic Hamlet; đã kiểm `45/45` contact sheets + `12` spot frames & `video-sound` (`63/63` cảnh margin `>= 10.3 dB`); xem [`08_FINAL_QC.md`](long/en/08_FINAL_QC.md) | Đã thay bằng bản bỏ container `D-217` |
| 2026-12-14 | `long/en` (`16:9`) | [`VP-039_en`](produce/VP-039_en/project.json) $\rightarrow$ `weapons-of-the-vietnam-war-explained.mkv` + `.srt` | `539.77 s` (`09:00`), `1920×1080 @ 30 fps`, `188.78 MiB`, `-14.7 LUFS`, `-1.6 dBTP`, `0` C2PA, `137` cue SRT (`0482d6b711cd` / `7dda2779e4d8`) | `0` FLAG (`--workers 5 --scene-cache on`, `h264_nvenc`, `705.67 s`); hoàn tất rebuild bỏ container `S06/S12/S45/S53` (`D-217`/`BP-05`) + chẻ nhịp `S09` (`PL-371`); đã kiểm sheets cảnh sửa + `12` spot frames (`VI-2` hết tĩnh ở `S53`) | 🟡 Chờ Owner duyệt (`HG-3`) |
| 2026-12-14 | `short/en` (`9:16`) | [`VP-040_en`](produce/VP-040_en/project.json) $\rightarrow$ `weapons-of-the-vietnam-war-explained.mkv` + `_CC_youtube.srt` | `63.10 s`, `1080×1920 @ 30 fps`, `23.07 MiB`, `-14.6 LUFS`, `-1.6 dBTP`, `0` C2PA, `16` cue SRT (`5c6ef5763dd5`) | **V1 Cut Review (`🟡 Cần sửa`):** `1` `FLAG` (`VI-1` khung đen `14.3–14.5 s` đầu `S03`), `Mức chặn` phụ đề `~19 px` tại `y≈1685–1714` & `source_line` `~17 px` tại `y≈90–111` (lệch `pack.json` `16:9`), `Mức cao` chữ `MAT-49` tràn `x=944 > 918` (`S05`), scrim `S07` đè nửa chữ đoạn `67.a`, nhãn plate `19–23 px` nhỏ, `S03` dính biên/bờ biển & viền cao `y≈1765`, `S07` đứng hình `VI-2`, `v-m` `9.3/10.1 dB` (`S07/S09`). | Đã thay bằng bản sửa `v2` (`a35d51dd8feb`) |
| 2026-12-14 | `short/en` (`9:16`) | [`VP-040_en`](produce/VP-040_en/project.json) $\rightarrow$ `weapons-of-the-vietnam-war-explained.mkv` + `_CC_youtube.srt` | `63.10 s` (`1893` frames), `1080×1920 @ 30 fps`, `24.11 MiB`, `-14.6 LUFS`, `-1.6 dBTP`, `0` C2PA, `24` cue SRT (`a35d51dd8feb` / `6f86f54de7d0`) | **V2 Master Built (`🟢 0 FLAG`):** Rebuild `--workers 5 --scene-cache on`, `h264_nvenc`: sửa sạch toàn bộ lỗi `v1` (`pack.json` Short `size: 80` `~45 px` / `bottom: 0.705` / `max_chars: 33`; `FX-19` `y≈236 px`; `S03` `fill=true` + `crossfade 0.45s` + `PL-503` + `Hoàng Sa/Trường Sa` `side=r`; `S05` lùi trái `MAT-49`; `S07` scrim `0.514` + `move 1.03`; `S10` `22 px` 2 dòng; `BGM-24` nâng `v-m >= 13.2 dB`); đã kiểm `6/6` contact sheets & `5` khung full-res + `Publish-Pack.md` + [`08_FINAL_QC.md`](short/en/08_FINAL_QC.md) | 🟡 Chờ Owner duyệt (`HG-3`) |
