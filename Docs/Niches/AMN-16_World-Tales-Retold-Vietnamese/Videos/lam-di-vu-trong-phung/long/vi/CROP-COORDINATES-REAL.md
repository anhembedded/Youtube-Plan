# CROP-COORDINATES-REAL — Làm Đĩ AMN-16 (đo thật trên ảnh)

- Đo ngày 2026-12-23 trên **69 trang** (PG01–PG64 gồm A/B), ảnh nguồn 2048×1152. **Panel thật: 217** so với **187** panel dự kiến trong `06_COMIC_PAGE_DIRECTION.md` (chênh **+30**; sau khi đo lại 9 trang gen lại PG04-full6, PG07-full2, PG11-full9, PG12-full4, PG14-full8, PG15-full3, PG16-full8, PG17-full6, PG22-full4 ngày 2026-12-23).
- Nguồn trang: 18 bản mới `-full*` theo danh sách được giao (PG01-full2, PG04-full6, PG05-full5, PG06-full2, PG07-full2, PG11-full9, PG12-full4, PG14-full8, PG15-full3, PG16-full8, PG17-full6, PG19A-full3, PG19B-full3, PG20-full1, PG22-full4, PG44A-full5, PG53-full1, PG59-full2); 51 trang còn lại dùng canonical `images/PGxx.webp`.
- Tọa độ `[x_min, y_min, x_max, y_max]` theo **% kích thước trang**, thứ tự đọc G1, G2, … (trái→phải, trên→dưới; panel cao/inset xếp theo góc trên-trái). Crop trừ gutter/lề kem; trang 1 panel ghi `[0, 0, 100, 100]`. Không dùng template provisional (kể cả y=85%).
- Phương pháp: (1) mask gutter kem ấm (mẫu ~RGB 245,225,180) + tách đệ quy theo dải kem spanning toàn vùng, trim lề kem; (2) trang gutter tối/mảnh không kem: đo seam bằng gradient discontinuity dọc toàn span trong vùng layout quan sát được; (3) kiểm mắt contact sheet overlay cả 69 trang, sửa tay các trang inset/breakout (PG29, PG31A, PG32A).
- **Promote regen A/B/C 2026-12-23:** đo lại 26 master thay canonical (A: PG08, PG10, PG16, PG17, PG18, PG21, PG23, PG24, PG25, PG30, PG31A, PG31B, PG32A, PG32B, PG33, PG40, PG42, PG43A, PG52; C: PG26, PG27, PG28, PG29, PG35, PG36, PG38) bằng seam gradient theo span panel + band gutter kem thật, kiểm mắt overlay contact sheet 26/26; 98 panel trên 26 trang, PG40 tăng 5→6 panel nên tổng 216→217. PG45/PG51 gen lại riêng và promote 2026-12-23 sau review PASS độc lập (toàn khung 2048×1152, 2 panel/trang, gutter đen mảnh giữa, tổng vẫn 217 panel): PG45 gutter x≈1095–1106px, PG51 gutter x≈1089–1103px, đo cột tối + kiểm mắt overlay/gutter zoom. Seam tối/mảnh (PG26, PG27 cột trái, PG33 cột dưới-phải, PG35, PG38 lệch hàng, PG40, PG43A) độ tin cậy trung bình, sai số mép ước ±~0.3–0.5%; còn lại cao ±~0.15%. PG25 panel trên-phải là khách già có ria, không phải Kim — không crop lẻ gán vai Kim (theo REVIEW-REGEN-A).
- Overlay mẫu kiểm chứng: `crop-overlays/` (9 trang gen lại đo lại ghi đè/tạo mới overlay PG04, PG07, PG11, PG12, PG14, PG15, PG16, PG17, PG22; các take -full còn lại: PG01-full2, PG05-full5, PG06-full2, PG19A-full3, PG19B-full3, PG44A-full5, PG59-full2; cộng PG03, PG23, PG29, PG31A, PG32A, PG47 từ đợt trước).

## Bảng tọa độ

| Trang | File nguồn | Layout dự kiến | Panel thật | Lệch so comic direction | Độ tin cậy | Tọa độ panel (% ) |
|---|---|---|---:|---|---|---|
| PG01 | `images/PG01-full2.webp` | L3 (3) | 3 | — | cao | G1 [0.24, 0.61, 49.85, 99.48]; G2 [50.15, 0.61, 99.71, 45.57]; G3 [50.15, 46.01, 99.71, 99.48] |
| PG02 | `images/PG02.webp` | L3 (3) | 4 | 3→4 panel (phải chia 3) | cao | G1 [0.00, 1.22, 49.51, 98.87]; G2 [50.49, 1.22, 100.00, 33.59]; G3 [50.49, 34.98, 100.00, 66.93]; G4 [50.49, 68.49, 100.00, 98.87] |
| PG03 | `images/PG03.webp` | T4 (4) | 4 | số panel bằng, topology lệch: T4 dự kiến → trái cao + 3 phải | cao | G1 [0.00, 0.00, 51.95, 100.00]; G2 [52.83, 0.00, 100.00, 32.03]; G3 [52.83, 33.51, 100.00, 65.62]; G4 [52.83, 67.10, 100.00, 100.00] |
| PG04 | `images/PG04-full6.webp` | L3 (3) | 1 | 3→1 (một panel toàn cảnh, không gutter/seam) | cao | G1 [0, 0, 100, 100] |
| PG05 | `images/PG05-full5.webp` | M3 (3) | 3 | số/topology khớp; G2 cảm xúc không lớn nhất (rộng ~31% so G1/G3 ~34%) | cao | G1 [0.00, 0.00, 34.23, 100.00]; G2 [34.38, 0.00, 65.62, 100.00]; G3 [65.72, 0.00, 100.00, 100.00] |
| PG06 | `images/PG06-full2.webp` | L2 (2) | 2 | — | cao | G1 [0.00, 0.00, 58.25, 100.00]; G2 [59.23, 0.00, 100.00, 100.00] |
| PG07 | `images/PG07-full2.webp` | L2 (2) | 2 | — | cao | G1 [0.00, 0.00, 66.55, 100.00]; G2 [67.38, 0.00, 100.00, 100.00] |
| PG08 | `images/PG08.webp` | T4 (4) | 4 | số bằng, topology lệch: T4 → trái cao + 3 phải | cao | G1 [0.00, 0.00, 65.62, 100.00]; G2 [65.92, 0.00, 100.00, 34.31]; G3 [65.92, 34.61, 100.00, 67.56]; G4 [65.92, 67.86, 100.00, 100.00] |
| PG09 | `images/PG09.webp` | L3 (3) | 3 | — | cao | G1 [0.00, 0.00, 50.05, 100.00]; G2 [50.78, 0.00, 100.00, 50.43]; G3 [50.83, 51.74, 100.00, 100.00] |
| PG10 | `images/PG10.webp` | L2 (2) | 2 | — | cao | G1 [0.00, 0.00, 61.52, 100.00]; G2 [61.82, 0.00, 100.00, 100.00] |
| PG11 | `images/PG11-full9.webp` | T4 (4) | 4 | số bằng, topology lệch: T4 dự kiến (trên rộng + 3 dưới) → trên-trái + 2 dưới-trái/giữa + phải cao; G xếp theo thứ tự đọc/reveal | cao | G1 [0.00, 0.00, 70.65, 50.35]; G2 [0.00, 51.65, 29.39, 100.00]; G3 [30.22, 51.65, 70.65, 100.00]; G4 [71.48, 0.00, 100.00, 100.00] |
| PG12 | `images/PG12-full4.webp` | L3 (3) | 3 | — | trung bình | G1 [0.00, 0.00, 49.80, 100.00]; G2 [50.05, 0.00, 100.00, 49.65]; G3 [50.05, 49.83, 100.00, 100.00] |
| PG13 | `images/PG13-full1.webp` | L3 (3) | 3 | — (gen lại theo anchor Lưu owner 2026-12-23) | cao | G1 [0.00, 0.00, 52.70, 100.00]; G2 [52.85, 0.00, 100.00, 50.10]; G3 [52.85, 50.30, 100.00, 100.00] |
| PG14 | `images/PG14-full9.webp` | L3 (3) | 3 | — (gen lại theo anchor Lưu owner) | cao | G1 [0.00, 0.00, 54.30, 100.00]; G2 [54.45, 0.00, 100.00, 50.20]; G3 [54.45, 50.40, 100.00, 100.00] |
| PG15 | `images/PG15-full3.webp` | L2 (2) | 2 | — | cao | G1 [0.00, 0.00, 60.35, 100.00]; G2 [60.50, 0.00, 100.00, 100.00] |
| PG16 | `images/PG16.webp` | L3 (3) | 3 | — (regen A promote 2026-12-23) | cao | G1 [0.00, 0.00, 60.40, 100.00]; G2 [60.70, 0.00, 100.00, 49.85]; G3 [60.70, 50.15, 100.00, 100.00] |
| PG17 | `images/PG17.webp` | L3 (3) | 3 | — (regen A promote 2026-12-23) | cao | G1 [0.00, 0.00, 49.85, 100.00]; G2 [50.15, 0.00, 100.00, 51.07]; G3 [50.15, 51.37, 100.00, 100.00] |
| PG18 | `images/PG18.webp` | L3 (3) | 3 | — (regen A promote 2026-12-23) | cao | G1 [0.00, 0.00, 49.85, 100.00]; G2 [50.15, 0.00, 100.00, 51.33]; G3 [50.15, 51.63, 100.00, 100.00] |
| PG19A | `images/PG19A-full3.webp` | T3 (3) | 3 | số/topology khớp; nội dung lệch job: không panel vật chứng Kim (xem Remap) | cao | G1 [0.00, 0.00, 100.00, 51.30]; G2 [0.00, 51.65, 49.85, 100.00]; G3 [50.05, 51.65, 100.00, 100.00] |
| PG19B | `images/PG19B-full3.webp` | L3 (3) | 3 | — | cao | G1 [0.00, 0.00, 51.51, 100.00]; G2 [51.81, 0.00, 100.00, 49.48]; G3 [51.81, 49.91, 100.00, 100.00] |
| PG20 | `images/PG20-full1.webp` | L2 (2) | 2 | — | cao | G1 [0.00, 0.00, 62.21, 100.00]; G2 [62.35, 0.00, 100.00, 100.00] |
| PG21 | `images/PG21.webp` | L3 (3) | 3 | — | cao | G1 [0.00, 0.00, 49.71, 100.00]; G2 [50.24, 0.00, 100.00, 49.57]; G3 [50.24, 50.43, 100.00, 100.00] |
| PG22 | `images/PG22-full4.webp` | L2 (2) | 2 | — | cao | G1 [0.00, 0.00, 65.09, 100.00]; G2 [65.28, 0.00, 100.00, 100.00] |
| PG23 | `images/PG23.webp` | T3 (3) | 3 | — | cao | G1 [0.00, 0.00, 100.00, 44.44]; G2 [0.00, 47.57, 49.22, 100.00]; G3 [50.93, 47.57, 100.00, 100.00] |
| PG24 | `images/PG24.webp` | L3 (3) | 3 | — | cao | G1 [0.00, 0.00, 50.92, 100.00]; G2 [51.22, 0.00, 100.00, 48.55]; G3 [51.22, 48.85, 100.00, 100.00] |
| PG25 | `images/PG25.webp` | L3 (3) | 3 | — | cao | G1 [0.00, 0.00, 51.32, 100.00]; G2 [52.20, 0.00, 100.00, 47.66]; G3 [52.20, 49.22, 100.00, 100.00] |
| PG26 | `images/PG26.webp` | L3 (3) | 3 | — | trung bình | G1 [0.00, 0.00, 51.51, 100.00]; G2 [51.81, 0.00, 100.00, 50.89]; G3 [51.81, 51.19, 100.00, 100.00] |
| PG27 | `images/PG27.webp` | T4 (4) | 4 | số bằng, topology lệch: T4 → trái cao + giữa 2 + phải cao | trung bình | G1 [0.00, 0.00, 41.89, 100.00]; G2 [42.19, 0.00, 74.80, 54.28]; G3 [75.10, 0.00, 100.00, 100.00]; G4 [42.19, 54.58, 74.80, 100.00] |
| PG28 | `images/PG28.webp` | L3 (3) | 3 | — | cao | G1 [0.00, 0.00, 49.90, 100.00]; G2 [50.20, 0.00, 100.00, 49.94]; G3 [50.20, 50.24, 100.00, 100.00] |
| PG29 | `images/PG29.webp` | L2 (2) | 3 | 2→3 (T3) + breakout đầu nhân vật vượt khung panel dưới-trái | cao | G1 [0.00, 0.00, 100.00, 52.69]; G2 [0.00, 53.12, 49.85, 100.00]; G3 [50.10, 53.12, 100.00, 100.00] |
| PG30 | `images/PG30.webp` | L3 (3) | 3 | — | cao | G1 [0.00, 0.00, 55.37, 100.00]; G2 [55.67, 0.00, 100.00, 50.54]; G3 [55.67, 50.84, 100.00, 100.00] |
| PG31A | `images/PG31A.webp` | T3 (3) | 5 | 3→5 (trái chia 2 + phải chia 3) | cao | G1 [0.00, 0.00, 55.61, 64.78]; G2 [55.91, 0.00, 100.00, 33.53]; G3 [55.91, 33.83, 100.00, 64.78]; G4 [0.00, 65.08, 55.61, 100.00]; G5 [55.91, 65.08, 100.00, 100.00] |
| PG31B | `images/PG31B.webp` | L3 (3) | 5 | 3→5 | cao | G1 [0.00, 0.00, 52.05, 51.33]; G2 [52.35, 0.00, 100.00, 51.33]; G3 [0.00, 51.63, 36.67, 100.00]; G4 [36.97, 51.63, 68.75, 100.00]; G5 [69.05, 51.63, 100.00, 100.00] |
| PG32A | `images/PG32A.webp` | T4 (4) | 4 | số bằng, topology lệch: T4 → trên rộng + inset dưới-trái chồng lên + 2 dưới | cao | G1 [0.00, 0.00, 100.00, 56.60]; G2 [0.00, 49.22, 33.40, 100.00]; G3 [33.84, 57.20, 67.53, 100.00]; G4 [67.97, 57.20, 100.00, 100.00] |
| PG32B | `images/PG32B.webp` | L3 (3) | 3 | số bằng, topology lệch: L3 → 3 cột dọc | cao | G1 [0.00, 0.00, 49.76, 100.00]; G2 [50.24, 0.00, 72.90, 100.00]; G3 [73.44, 0.00, 100.00, 100.00] |
| PG33 | `images/PG33.webp` | L3 (3) | 5 | 3→5 | trung bình | G1 [0.00, 0.00, 66.06, 55.67]; G2 [66.36, 0.00, 100.00, 55.67]; G3 [0.00, 55.97, 57.52, 100.00]; G4 [57.82, 55.97, 80.61, 100.00]; G5 [80.91, 55.97, 100.00, 100.00] |
| PG34 | `images/PG34.webp` | T3 (3) | 5 | 3→5 | cao | G1 [0.00, 0.00, 54.98, 52.34]; G2 [56.40, 0.00, 100.00, 52.34]; G3 [0.00, 54.95, 41.06, 100.00]; G4 [42.48, 54.95, 73.34, 100.00]; G5 [74.76, 54.95, 100.00, 100.00] |
| PG35 | `images/PG35.webp` | L3 (3) | 4 | 3→4 | trung bình | G1 [0.00, 0.00, 49.85, 58.01]; G2 [50.15, 0.00, 100.00, 38.83]; G3 [50.15, 39.13, 100.00, 100.00]; G4 [0.00, 58.31, 49.85, 100.00] |
| PG36 | `images/PG36.webp` | L3 (3) | 8 | 3→8 (lưới 4+4, cột trên/dưới lệch nhau) | cao | G1 [0.00, 0.00, 21.88, 54.25]; G2 [22.17, 0.00, 49.76, 54.25]; G3 [50.10, 0.00, 81.05, 54.25]; G4 [81.35, 0.00, 100.00, 54.25]; G5 [0.00, 54.77, 21.88, 100.00]; G6 [22.17, 54.77, 49.76, 100.00]; G7 [50.10, 54.77, 75.83, 100.00]; G8 [76.12, 54.77, 100.00, 100.00] |
| PG37 | `images/PG37.webp` | L2 (2) | 3 | 2→3 (3 cột) | cao | G1 [0.00, 0.61, 27.69, 99.05]; G2 [28.27, 0.61, 61.72, 99.05]; G3 [62.30, 0.61, 100.00, 99.13] |
| PG38 | `images/PG38.webp` | L3 (3) | 4 | 3→4 (2×2 lệch hàng: phải chia ở y≈50, trái ở y≈58) | trung bình | G1 [0.00, 0.00, 61.72, 58.18]; G2 [62.02, 0.00, 100.00, 49.94]; G3 [62.02, 50.24, 100.00, 100.00]; G4 [0.00, 58.48, 61.72, 100.00] |
| PG39 | `images/PG39.webp` | L2 (2) | 2 | — | cao | G1 [0.78, 2.17, 50.98, 97.83]; G2 [52.25, 2.17, 99.27, 97.83] |
| PG40 | `images/PG40.webp` | L3 (3) | 6 | 3→6 | trung bình | G1 [0.00, 0.00, 50.44, 37.70]; G2 [50.74, 0.00, 100.00, 37.70]; G3 [0.00, 38.00, 66.99, 71.12]; G4 [67.29, 38.00, 100.00, 100.00]; G5 [0.00, 71.42, 32.17, 100.00]; G6 [32.47, 71.42, 66.99, 100.00] |
| PG41 | `images/PG41.webp` | L3 (3) | 5 | 3→5 | cao | G1 [0.00, 0.00, 51.42, 46.88]; G2 [52.78, 0.00, 74.46, 46.88]; G3 [75.83, 0.00, 100.00, 46.88]; G4 [0.00, 49.48, 37.50, 100.00]; G5 [38.92, 49.39, 100.00, 100.00] |
| PG42 | `images/PG42.webp` | L2 (2) | 2 | — | cao | G1 [0.00, 0.00, 49.85, 100.00]; G2 [50.15, 0.00, 100.00, 100.00] |
| PG43A | `images/PG43A.webp` | L3 (3) | 6 | 3→6 | trung bình | G1 [0.00, 0.00, 53.61, 42.91]; G2 [53.91, 0.00, 100.00, 42.91]; G3 [0.00, 43.21, 37.06, 100.00]; G4 [37.36, 43.21, 70.26, 71.73]; G5 [70.56, 43.21, 100.00, 71.73]; G6 [37.36, 72.03, 100.00, 100.00] |
| PG43B | `images/PG43B.webp` | L2 (2) | 2 | — | cao | G1 [0.88, 2.00, 69.58, 98.09]; G2 [70.51, 1.91, 99.12, 98.00] |
| PG44A | `images/PG44A-full5.webp` | T3 (3) | 3 | số/topology khớp; hàng dưới chia 43.5/56.5 thay vì 58/42 provisional | trung bình | G1 [0.00, 0.00, 100.00, 48.35]; G2 [0.00, 48.87, 43.46, 100.00]; G3 [43.65, 48.87, 100.00, 100.00] |
| PG44B | `images/PG44B.webp` | L3 (3) | 6 | 3→6 | cao | G1 [0.20, 0.52, 31.79, 58.59]; G2 [32.42, 0.52, 72.41, 48.70]; G3 [73.10, 0.52, 99.46, 48.70]; G4 [0.34, 59.38, 31.79, 99.48]; G5 [32.47, 49.39, 74.27, 99.48]; G6 [74.90, 49.48, 99.56, 99.39] |
| PG45 | `images/PG45.webp` | L2 (2) | 2 | — | cao | G1 [0.00, 0.00, 53.47, 100.00]; G2 [54.05, 0.00, 100.00, 100.00] |
| PG46 | `images/PG46.webp` | L3 (3) | 3 | — | cao | G1 [0.93, 1.65, 51.03, 98.18]; G2 [52.10, 1.65, 98.93, 48.87]; G3 [52.10, 50.52, 98.93, 98.18] |
| PG47 | `images/PG47.webp` | L3 (3) | 3 | — | cao | G1 [0.49, 0.61, 53.32, 99.31]; G2 [53.81, 0.69, 99.56, 49.48]; G3 [53.81, 50.35, 99.56, 99.31] |
| PG48 | `images/PG48.webp` | L2 (2) | 2 | — | cao | G1 [0.00, 0.00, 66.65, 100.00]; G2 [67.77, 0.00, 100.00, 100.00] |
| PG49 | `images/PG49.webp` | T3 (3) | 3 | số bằng, topology lệch: T3 → L3 | cao | G1 [0.49, 0.78, 49.61, 98.96]; G2 [50.49, 0.78, 99.51, 49.83]; G3 [50.44, 51.13, 99.51, 98.96] |
| PG50 | `images/PG50.webp` | L3 (3) | 3 | — | trung bình | G1 [0.00, 0.00, 60.30, 100.00]; G2 [60.45, 0.00, 100.00, 50.26]; G3 [60.45, 50.43, 100.00, 100.00] |
| PG51 | `images/PG51.webp` | L2 (2) | 2 | — | cao | G1 [0.00, 0.00, 53.17, 100.00]; G2 [53.91, 0.00, 100.00, 100.00] |
| PG52 | `images/PG52.webp` | L2 (2) | 3 | 2→3 (L3) | cao | G1 [0.00, 0.00, 53.51, 100.00]; G2 [53.81, 0.00, 100.00, 51.59]; G3 [53.81, 51.89, 100.00, 100.00] |
| PG53 | `images/PG53-full1.webp` | T4 (4) | 3 | 4→3 (T3) | trung bình | G1 [0.00, 0.00, 100.00, 48.52]; G2 [0.00, 48.61, 66.55, 100.00]; G3 [66.65, 48.61, 100.00, 100.00] |
| PG54 | `images/PG54.webp` | L2 (2) | 2 | — | cao | G1 [0.00, 0.00, 65.09, 100.00]; G2 [66.06, 0.00, 100.00, 100.00] |
| PG55 | `images/PG55.webp` | L2 (2) | 3 | 2→3 (L3) | cao | G1 [0.98, 2.00, 51.03, 97.92]; G2 [52.15, 2.00, 98.93, 48.78]; G3 [52.15, 50.69, 98.93, 97.92] |
| PG56 | `images/PG56.webp` | T3 (3) | 3 | số bằng, topology lệch: T3 → L3 | cao | G1 [0.00, 0.00, 50.05, 100.00]; G2 [50.15, 0.00, 100.00, 49.13]; G3 [50.15, 49.91, 100.00, 100.00] |
| PG57 | `images/PG57.webp` | L2 (2) | 4 | 2→4 (phải cao + trái chia 3) | cao | G1 [1.12, 2.00, 49.37, 48.09]; G2 [50.59, 2.00, 64.45, 48.09]; G3 [65.67, 2.00, 98.88, 97.83]; G4 [1.07, 50.26, 64.45, 97.92] |
| PG58 | `images/PG58.webp` | 1 (1) | 1 | — | cao | G1 [0, 0, 100, 100] |
| PG59 | `images/PG59-full2.webp` | L2 (2) | 2 | — | cao | G1 [0.00, 0.00, 56.15, 100.00]; G2 [56.35, 0.00, 100.00, 100.00] |
| PG60 | `images/PG60.webp` | 1 (1) | 1 | — | cao | G1 [0, 0, 100, 100] |
| PG61 | `images/PG61.webp` | T4 (4) | 4 | số bằng, topology lệch: T4 → trái cao + 3 phải | cao | G1 [0.98, 1.65, 49.46, 98.18]; G2 [50.54, 1.65, 98.93, 32.38]; G3 [50.54, 34.11, 98.93, 66.49]; G4 [50.54, 68.32, 98.97, 98.26] |
| PG62 | `images/PG62.webp` | T3 (3) | 3 | số bằng, topology lệch: T3 → L3 | cao | G1 [0.00, 0.00, 49.61, 100.00]; G2 [50.44, 0.00, 100.00, 49.65]; G3 [50.44, 50.87, 100.00, 100.00] |
| PG63 | `images/PG63.webp` | 1 (1) | 1 | — | cao | G1 [0, 0, 100, 100] |
| PG64 | `images/PG64.webp` | 1 (1) | 1 | — | cao | G1 [0, 0, 100, 100] |

## Remap reveal — các take `-full` đo lại (cập nhật 9 trang gen lại 2026-12-23)

G xếp theo **thứ tự đọc/reveal** (chỉ PG11 khác thứ tự góc-trên-trái: panel phải cao là G4). Job/cue gốc lấy từ `06_COMIC_PAGE_DIRECTION.md`; panel thừa gán job phụ, panel thiếu gộp cue vào panel kề/zoom vùng.

| Trang | Panel thật → job / reveal cue |
|---|---|
| PG01 | G1 Quý tiền cảnh cầm mũ + người kể quay lưng + cửa đỏ (Huyền mờ trong cửa, chưa lộ mặt) → establish/withhold · T001–T002. G2 cận mũ phớt trên gạch ướt → evidence · T003. G3 lộ mặt Huyền áo đỏ khung cửa → turn/hold · T004. |
| PG04 | **1 panel toàn cảnh, thiếu 2 panel** → reveal bằng zoom/pan vùng trên cùng G1, không cắt panel: T017 mở toàn khung `[0, 0, 100, 100]`; T017–T018 đẩy về cha khăn xếp/gile chống gậy giữa-phải `[38, 0, 58, 100]`; T019 vùng mẹ áo đen bên mâm trầu + vợ bé áo kem hoa hồng cầm quạt mở `[0, 25, 44, 100]`; T020 vùng Huyền áo trắng mép cửa phải `[78, 0, 100, 100]`, cuối câu mở lại toàn khung cho ý “Âu hóa nửa mùa” (thẻ chú thích T018/T020 giữ như direction). Vùng zoom là tọa độ đạo diễn xấp xỉ trên panel, không phải gutter thật. |
| PG05 | G1 mẹ khâu áo + Huyền ngồi cạnh → establish · T021–T022. G2 cận tay mẹ kim khựng giữa mũi khâu → evidence/turn · T023–T026. G3 Huyền đứng lặng cạnh cửa buồng khép → hold · T027 (không có kéo cắt chỉ/mẹ ngoài trọng tâm trong hình: tiếng kéo chỉ là âm thanh, không chờ vật chứng). |
| PG06 | G1 vòng bạn chụm đầu thì thầm, không ai nhìn Huyền → establish · T028–T029. G2 Huyền ôm sách đứng tách ngoài vòng → react/hold · T030 (hình tách hẳn, không “ngồi nghe cười theo” như lời dẫn — giữ làm hold cô lập). |
| PG07 | G1 Huyền áo trắng bên đèn dầu, bóng lớn trên vách, nhìn vào khoảng tối cạnh cửa chớp khép → establish/withhold · T031. G2 cận tay trên trang vở trắng, sách giáo khoa khép bên cạnh, lọ mực/đèn dầu mép trên → evidence/hold · T032–T033. |
| PG11 | G1 bạn gái áo hồng tân thời rủ rê + Huyền áo trắng giữ khoảng cách (trên-trái) → establish · T045–T046. G2 cận Huyền tóc dài xõa cài hoa trắng cúi xoay tách ngập ngừng (dưới-trái) → react · T047–T050 (thoại bạn gái T048/T050 phát trên mặt Huyền nghe, bạn không có trong panel). G3 dưới bàn giày cao gót hồng của bạn (quần lụa hồng nhạt) cạnh guốc mộc quai đen Huyền đang mang (dưới-giữa) → evidence/turn · T051. G4 Huyền chân trần bước vào tiệm may, guốc mộc để ngoài bậc cửa (phải cao) → hold · T052. |
| PG12 | G1 Huyền áo hồng trước gương chạm cổ áo → turn · T053 (câu dài: zoom chậm trong panel). G2 Quý vest đen mũ phớt sau cột điện lộ nửa người cầm giấy → react · T054–T055. G3 Huyền bước qua phố, Quý nhỏ hậu cảnh sau cột, cửa nhà hé sáng có bóng người trong cửa → evidence/hold · T056 (bóng trong cửa không rõ là Lưu cầm sách: nửa cuối T056 giữ G3/đẩy về cửa sáng, Lưu để trang sau giới thiệu). |
| PG14 | G1 hai người hai phía đèn, bóng trên vách gần hơn thân → establish · T062–T064. G2 cận Lưu tay đặt phẳng trên bàn → turn · T065–T067 (T066 Huyền hỏi phát trên mặt Lưu nghe). G3 cận Huyền áo đỏ nghe, nụ cười nhẹ → react/hold · T068. |
| PG15 | G1 hành lang trống, trà nguội trên bàn nhỏ, Huyền xa cửa tay chạm khung cửa → establish/counterpoint · T069. G2 vệt sáng dưới cửa khép + bóng chân trên sàn + bóng hai người nhập một trên vách → withhold/hold · T070. |
| PG16 | G1 Huyền áo hồng cúi bên cửa sổ, vở mở hai trang trắng, bút đặt ngang trên trang phải → evidence · T071. G2 Huyền ngẩng mặt nhìn nắng ngoài cửa sổ → react · T072. G3 cận Huyền quay sang phải ngoài khung, ánh mắt quyết định → turn/hold · T073 (Lưu ngoài khung). Khớp L3 dự kiến, không còn gộp cue như PG16-full7. |
| PG17 | G1 Huyền áo hồng bên bàn học sách mở, cúi giữ mép trang → establish/withhold · T074. G2 mẹ áo đen đứng ở cửa không bước vào → turn · T075. G3 cận tay Huyền che phong thư trên trang sách → evidence/hold · T076. Lưu ý crop: đèn dầu mép phải G1 bị seam cắt cụt sẵn trong hình gốc. |
| PG19A | G1 cả nhà quanh bàn cơm, cha đầu bàn tuyên bố, mẹ cúi, vợ bé cầm quạt, Huyền mép bàn → establish · T083–T084, **gộp luôn T085: không có panel vật chứng Kim** (không chìa khóa ô tô/ly rượu cận, không mặt Kim) — T085 giữ G1 zoom chậm về phía cha/bàn ăn, “xi-vi” của Kim do lời dẫn gánh, không cắt sang panel khác. G2 cận Huyền cầm đũa khựng, nghe → react (job phụ thay evidence) · T086 + T088. G3 qua vai Huyền: cha đối đáp, mẹ cúi cạnh → counterpoint/react · T087 + T089. (Reveal G2↔G3 luân phiên theo lượt thoại; nếu dựng một chiều không quay lại thì G2 = T086–T087, G3 = T088–T089.) |
| PG19B | G1 cận Huyền hỏi ngược nhìn mẹ (mẹ quay lưng tiền cảnh, vợ bé hậu cảnh) → turn · T090. G2 cận tay mẹ gấp góc khăn, mặt ngoài khung → evidence · T091. G3 Huyền chết lặng cầm giấy hẹn, cha đập bàn hậu cảnh → hold · T092. |
| PG22 | G1 xe hoa + cổng, khách tiễn hậu cảnh, Huyền áo gấm đỏ lặng sau cửa kính xe → establish · T101. G2 cận bánh xe + cổng song sắt khép, người đứng sau cổng, hoa/pháo giấy đỏ trên gạch nắng → hold · T102 (bánh xe tĩnh, không lăn). |
| PG44A | G1 Huyền áo đỏ liệt kê đều đối diện bà chủ cầm sổ, đèn đỏ giữa hai người → turn · T179. G2 qua vai bà chủ mở sổ nợ, Huyền nghe → react · T180. G3 echo: mẹ áo đen khâu áo trong vệt sáng mờ, bà chủ tiền cảnh quay lưng, sổ khép trên bàn → counterpoint/evidence · T180.1. |
| PG59 | G1 tay Tôi lật tới bìa sau, vệt mực nhòe không đọc được → evidence · T219. G2 cận trang cuối + bàn tay giữ yên, đèn dầu phản chiếu → hold · T220. |

## Đối chiếu tổng

- Trang đo được: **69/69**. Panel thật: **217**; dự kiến 187; chênh **+30** (PG13 gen lại theo anchor Lưu owner 4→3 panel) (đo lại 9 trang gen lại: PG16 2→3 so take full7, 8 trang còn lại giữ số panel; PG04 vẫn 1 panel so L3 dự kiến).
- Lệch số panel (20 trang): PG02 (3→4), PG04 (3→1), PG29 (2→3), PG31A (3→5), PG31B (3→5), PG33 (3→5), PG34 (3→5), PG35 (3→4), PG36 (3→8), PG37 (2→3), PG38 (3→4), PG40 (3→6), PG41 (3→5), PG43A (3→6), PG44B (3→6), PG52 (2→3), PG53 (4→3), PG55 (2→3), PG57 (2→4).
- Lệch topology, số panel bằng (10 trang): PG03, PG08, PG11, PG27, PG32A, PG32B, PG49, PG56, PG61, PG62.
- Khớp layout dự kiến: 39 trang (PG16-full8 nay khớp L3; PG04-full6 vẫn lệch số panel 3→1).

## Trang chưa đo chắc / cần quyết định khi crop

- **PG29** (cao, regen C sửa REVISE): hết breakout, đầu Kim nằm trọn panel dưới-trái, gutter kem rõ.
- **PG12-full4** (trung bình): seam dọc x≈49.9–50.05 trùng mép phải khung gương, không gutter riêng, seam ngang phải bắt đầu ở x≈50.05 — sai số ±~0.25%; seam ngang phải y≈49.65–49.83 rõ hơn (±~0.15%).
- **PG16-full8** (cao): seam tối dọc x≈60.50–60.64 toàn chiều cao, seam ngang phải y≈49.91–50.09 — 3 panel L3 khớp dự kiến, sai số mép ≤~0.15%.
- **PG17-full6** (trung bình): seam dọc x≈49.95–50.10 mảnh, gradient tỏa 49.85–50.20; seam ngang phải y≈51.04–51.30 tỏa — sai số ±~0.25%. Đèn dầu mép phải G1 bị seam cắt cụt trong hình gốc.
- **PG15-full3** (cao): seam dọc tối x≈60.35–60.50 liên tục toàn chiều cao, peak gradient rõ nhất trang — sai số ≤~0.15%.
- **PG44A-full5** (trung bình): seam ngang y≈48.44–48.78 tỏa (±~0.25%); seam dọc hàng dưới x≈43.55 rõ hơn.
- **PG04-full6** (cao): không gutter/seam panel nào (peak gradient chỉ là khung cửa sổ/cửa/tranh treo) — 1 panel thật, reveal bằng zoom vùng (xem Remap).
- **PG50** (trung bình): seam dọc yếu (0.16) — ±~0.3%.
- **PG53** (trung bình): seam dọc hàng dưới yếu (0.24).
- **PG32A** (cao, regen A): G2 inset dưới-trái chồng G1 (G2 bắt đầu y≈49.22, hàng dưới còn lại y≈57.20); rect G1 chứa vùng inset.
- **PG23** (cao, regen A): gutter kem ngang dày y≈44.44–47.57 và dọc x≈49.22–50.93, rect đã trừ trọn band kem; panel trên-phải khách ria không gán vai Kim khi crop lẻ.
- **PG22-full4** (cao): seam dọc x≈65.09–65.28 rõ — 2 panel, khớp L2.
- **PG45** (cao, promote 2026-12-23): toàn khung, gutter đen mảnh x≈1095–1106px (53.47–54.05%), panel phải bắt đầu x=1107px; đo cột tối (dark-frac >0.87 ở x=1095–1105) + kiểm mắt overlay và gutter zoom.
- **PG51** (cao, promote 2026-12-23): toàn khung, gutter đen mảnh x≈1089–1103px (53.17–53.91%), panel phải bắt đầu x=1104px; đo cột tối (dark-frac >0.85 ở x=1089–1102) + kiểm mắt overlay và gutter zoom.
- Các trang còn lại: gutter kem/seam rõ, overlay contact sheet khớp gutter — độ tin cậy cao, sai số mép ước ≤0.15% (~3px).

## Ghi chú thứ tự đọc

- PG27 (phải cao là G3, giữa-dưới G4), PG31A, PG32A, PG35/PG38 (lệch hàng: panel phải-dưới là G3, trái-dưới G4), PG40 (phải cao là G4), PG43A (trái cao dưới là G3), PG57: có panel cao/inset chồng hàng; thứ tự G xếp theo góc trên-trái của panel, không suy từ reveal cue — khi dựng reveal cần chốt lại thứ tự kể nếu khác. Riêng các take `-full` đo lại (mục Remap, gồm 9 trang gen lại) G xếp theo thứ tự đọc/reveal; PG11 panel phải cao là G4 (tiệm may, T052), không phải G2 theo góc trên-trái.
