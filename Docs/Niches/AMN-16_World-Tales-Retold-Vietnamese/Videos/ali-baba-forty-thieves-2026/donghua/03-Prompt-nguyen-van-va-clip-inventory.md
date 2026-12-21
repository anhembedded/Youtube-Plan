# Prompt nguyên văn + clip inventory — Donghua 3D AMN-16

## Quy tắc lưu prompt

1. Mọi prompt tạo clip/ảnh dùng cho bản dựng đều lưu **nguyên văn** (verbatim)
   trong hồ sơ tập, kèm mã cảnh/clip, ngày tạo, công cụ/AI tạo, ảnh/clip tham
   chiếu đã gửi kèm. Không tóm tắt thay nguyên văn.
2. Prompt gửi AI khác cũng lưu nguyên văn như một file riêng (ví dụ Ali Baba V7:
   `04-Prompt-gui-AI-khac-tao-clip-chen-thoai-AliBaba-V7.md`) để lần sau tái dùng
   đúng khóa nhân vật/trang phục, không viết lại từ trí nhớ.
3. STYLE LOCK + CHARACTER LOCK + WARDROBE LOCK là một phần nguyên văn của
   prompt; sửa khóa thì ghi phiên bản mới, không sửa đè bản đã dùng cho clip cũ.
4. GitHub giữ prompt/inventory dạng text; clip/ảnh/video gốc ở Drive/source-goc
   (`09-Source-goc`), repo chỉ ghi mã clip, SHA-256, kích thước, thời lượng.

## Inventory Ali Baba Donghua 3D V7 — nguồn gốc

- 21 gói ZIP `Ali7pack01–21` do chủ kênh cung cấp, tổng ~483 MB; giải nén
  165 file / ~506 MB, không zip-slip, không trùng tên.
- 161 clip MP4 1280×720 25fps **không tiếng**, tổng 874,96s, đúng thứ tự
  `full7.txt` (161/161, không thiếu, không thừa).
- 1 track tiếng `v7.m4a` AAC 48kHz stereo 874,96s (khớp tổng clip),
  -13,58 LUFS / TP -1,14 gốc.
- Phụ đề `v7.ass` 284 dòng (Narr trắng/Dia vàng, PlayRes 1280×720) +
  `Ali-Baba-V7.srt` 301 cue (ASS thiếu 17 dòng so với SRT; dòng vẫn có trong
  tiếng/hình gốc).
- Không tạo video AI mới cho bản V7 từ nguồn này; không ghi đè 21 pack gốc.

### Số file theo gói (từ `inventory.json` của builder)

| Gói | Số file |
|---|---|
| `Ali7pack01_1_re0m.zip` | 1 |
| `Ali7pack02_2_bn1q.zip` | 4 |
| `Ali7pack03_3_3uvw.zip` | 3 |
| `Ali7pack04_4_hqj8.zip` | 4 |
| `Ali7pack05_5_1vus.zip` | 7 |
| `Ali7pack06_6_95ad.zip` | 4 |
| `Ali7pack07_7_fqld.zip` | 5 |
| `Ali7pack08_8_3wyk.zip` | 5 |
| `Ali7pack09_9_9yu1.zip` | 6 |
| `Ali7pack10_10_9f36.zip` | 6 |
| `Ali7pack11_11_erxj.zip` | 7 |
| `Ali7pack12_12_slsp.zip` | 7 |
| `Ali7pack13_13_cehi.zip` | 8 |
| `Ali7pack14_14_yb9f.zip` | 9 |
| `Ali7pack15_15_exzf.zip` | 10 |
| `Ali7pack16_16_z92e.zip` | 10 |
| `Ali7pack17_17_11o4.zip` | 11 |
| `Ali7pack18_18_gs11.zip` | 12 |
| `Ali7pack19_19_yfo3.zip` | 14 |
| `Ali7pack20_20_865w.zip` | 17 |
| `Ali7pack21_21_8h1m.zip` | 15 |

Tổng: 165 file. SHA-256 từng file nằm trong `inventory.json` ở
source-goc/Drive của tập; không chép toàn bộ bảng hash vào repo để tránh
trùng lặp hai nguồn sự thật — khi cần đối chiếu, lấy từ source-goc.

### Thứ tự clip trên timeline gốc (clip-map, 161 clip)

Cột “Bắt đầu” là giây trên timeline gốc 874,96s trước mọi biên tập chèn thêm.

| # | Clip | Bắt đầu (s) | Dài (s) |
|---|---|---|---|
| 1 | `cutseg001.mp4` | 0.00 | 7.24 |
| 2 | `cutseg002.mp4` | 7.24 | 6.64 |
| 3 | `cutseg003.mp4` | 13.88 | 6.04 |
| 4 | `cutseg004.mp4` | 19.92 | 6.24 |
| 5 | `cutseg005.mp4` | 26.16 | 1.92 |
| 6 | `v7-5c34a5a20d.mp4` | 28.08 | 3.84 |
| 7 | `v7-c510d9e7e4.mp4` | 31.92 | 2.64 |
| 8 | `v7-7f10031a0a.mp4` | 34.56 | 3.88 |
| 9 | `v7-6def128d7c.mp4` | 38.44 | 3.52 |
| 10 | `v7-8e6d7d02bc.mp4` | 41.96 | 3.24 |
| 11 | `v7-f9e21a5681.mp4` | 45.20 | 7.80 |
| 12 | `cutseg007.mp4` | 53.00 | 8.68 |
| 13 | `cutseg008.mp4` | 61.68 | 5.44 |
| 14 | `cutseg009.mp4` | 67.12 | 4.80 |
| 15 | `v7-947f7831c1.mp4` | 71.92 | 3.92 |
| 16 | `v7-53d7788122.mp4` | 75.84 | 2.32 |
| 17 | `v7-09e5ae300e.mp4` | 78.16 | 2.48 |
| 18 | `v7-4c37295745.mp4` | 80.64 | 3.12 |
| 19 | `v7-6f3cc24dac.mp4` | 83.76 | 2.12 |
| 20 | `v7-0ba2dc8103.mp4` | 85.88 | 3.76 |
| 21 | `v7-dbf9ef6d9b.mp4` | 89.64 | 3.68 |
| 22 | `cutseg011.mp4` | 93.32 | 3.24 |
| 23 | `cutseg012.mp4` | 96.56 | 3.60 |
| 24 | `cutseg013.mp4` | 100.16 | 9.72 |
| 25 | `v7-32e0836473.mp4` | 109.88 | 8.20 |
| 26 | `v7-254caf53b9.mp4` | 118.08 | 3.52 |
| 27 | `v7-e2258d4c9f.mp4` | 121.60 | 2.80 |
| 28 | `v7-841a8eb42a.mp4` | 124.40 | 5.48 |
| 29 | `cutseg015.mp4` | 129.88 | 2.52 |
| 30 | `v7-a14c3ad742.mp4` | 132.40 | 8.40 |
| 31 | `v7-81f800199f.mp4` | 140.80 | 8.96 |
| 32 | `cutseg017.mp4` | 149.76 | 2.28 |
| 33 | `v7-52b6c52768.mp4` | 152.04 | 8.12 |
| 34 | `v7-dd3a1be523.mp4` | 160.16 | 4.16 |
| 35 | `cutseg019.mp4` | 164.32 | 1.96 |
| 36 | `v7-5745294d32.mp4` | 166.28 | 7.68 |
| 37 | `v7-1962deacd2.mp4` | 173.96 | 2.32 |
| 38 | `cutseg021.mp4` | 176.28 | 4.32 |
| 39 | `v7-8580a19798.mp4` | 180.60 | 8.04 |
| 40 | `v7-7976c30198.mp4` | 188.64 | 3.76 |
| 41 | `v7-ff49070cd9.mp4` | 192.40 | 2.96 |
| 42 | `v7-b3882392f7.mp4` | 195.36 | 2.76 |
| 43 | `cutseg023.mp4` | 198.12 | 3.52 |
| 44 | `cutseg024.mp4` | 201.64 | 4.20 |
| 45 | `cutseg025.mp4` | 205.84 | 7.68 |
| 46 | `cutseg026.mp4` | 213.52 | 4.76 |
| 47 | `cutseg027.mp4` | 218.28 | 3.64 |
| 48 | `cutseg028.mp4` | 221.92 | 9.80 |
| 49 | `cutseg029.mp4` | 231.72 | 4.76 |
| 50 | `v7-4ca99a4d01.mp4` | 236.48 | 2.72 |
| 51 | `v7-6acf85ed66.mp4` | 239.20 | 2.24 |
| 52 | `v7-429f6ec22e.mp4` | 241.44 | 5.16 |
| 53 | `v7-b69444bbdb.mp4` | 246.60 | 3.64 |
| 54 | `cutseg031.mp4` | 250.24 | 3.64 |
| 55 | `cutseg032.mp4` | 253.88 | 4.60 |
| 56 | `cutseg033.mp4` | 258.48 | 2.92 |
| 57 | `cutseg034.mp4` | 261.40 | 6.64 |
| 58 | `cutseg035.mp4` | 268.04 | 9.96 |
| 59 | `cutseg036.mp4` | 278.00 | 4.32 |
| 60 | `cutseg037.mp4` | 282.32 | 4.60 |
| 61 | `cutseg038.mp4` | 286.92 | 9.32 |
| 62 | `cutseg039.mp4` | 296.24 | 4.52 |
| 63 | `cutseg040.mp4` | 300.76 | 4.52 |
| 64 | `cutseg041.mp4` | 305.28 | 6.24 |
| 65 | `v7-1415a48f53.mp4` | 311.52 | 7.80 |
| 66 | `v7-f5188ebfe1.mp4` | 319.32 | 2.00 |
| 67 | `cutseg043.mp4` | 321.32 | 5.12 |
| 68 | `cutseg044.mp4` | 326.44 | 2.20 |
| 69 | `cutseg045.mp4` | 328.64 | 1.72 |
| 70 | `cutseg046.mp4` | 330.36 | 5.68 |
| 71 | `v7-fc709b2eb6.mp4` | 336.04 | 5.16 |
| 72 | `v7-fe8457a041.mp4` | 341.20 | 4.20 |
| 73 | `v7-f8aa445864.mp4` | 345.40 | 3.20 |
| 74 | `cutseg048.mp4` | 348.60 | 5.04 |
| 75 | `cutseg049.mp4` | 353.64 | 9.76 |
| 76 | `cutseg050.mp4` | 363.40 | 6.32 |
| 77 | `cutseg051.mp4` | 369.72 | 3.12 |
| 78 | `cutseg052.mp4` | 372.84 | 19.68 |
| 79 | `cutseg053.mp4` | 392.52 | 6.68 |
| 80 | `cutseg054.mp4` | 399.20 | 5.20 |
| 81 | `payment.mp4` | 404.40 | 3.76 |
| 82 | `cloth.mp4` | 408.16 | 3.00 |
| 83 | `alley.mp4` | 411.16 | 2.88 |
| 84 | `room.mp4` | 414.04 | 3.52 |
| 85 | `return5.mp4` | 417.56 | 2.84 |
| 86 | `funeral5.mp4` | 420.40 | 15.76 |
| 87 | `cutseg056.mp4` | 436.16 | 6.92 |
| 88 | `cutseg057.mp4` | 443.08 | 2.68 |
| 89 | `cutseg058.mp4` | 445.76 | 8.80 |
| 90 | `cutseg059.mp4` | 454.56 | 7.72 |
| 91 | `cutseg060.mp4` | 462.28 | 5.96 |
| 92 | `cutseg061.mp4` | 468.24 | 11.80 |
| 93 | `cutseg062.mp4` | 480.04 | 4.20 |
| 94 | `cutseg063.mp4` | 484.24 | 8.48 |
| 95 | `cutseg064.mp4` | 492.72 | 4.48 |
| 96 | `cutseg065.mp4` | 497.20 | 5.96 |
| 97 | `cutseg066.mp4` | 503.16 | 7.48 |
| 98 | `cutseg067.mp4` | 510.64 | 3.84 |
| 99 | `v7-9b6066cf0b.mp4` | 514.48 | 3.96 |
| 100 | `v7-39dda49ca5.mp4` | 518.44 | 8.08 |
| 101 | `v7-ab5fd08c1b.mp4` | 526.52 | 4.12 |
| 102 | `cutseg069.mp4` | 530.64 | 6.40 |
| 103 | `cutseg070.mp4` | 537.04 | 7.72 |
| 104 | `steady-mules.mp4` | 544.76 | 3.20 |
| 105 | `steady-welcome.mp4` | 547.96 | 1.52 |
| 106 | `steady-host.mp4` | 549.48 | 2.64 |
| 107 | `steady-dinner.mp4` | 552.12 | 1.88 |
| 108 | `steady-night.mp4` | 554.00 | 1.96 |
| 109 | `steady-kitchen.mp4` | 555.96 | 5.52 |
| 110 | `steady-pitcher.mp4` | 561.48 | 3.40 |
| 111 | `steady-jar.mp4` | 564.88 | 3.40 |
| 112 | `steady-listen.mp4` | 568.28 | 4.84 |
| 113 | `steady-realize.mp4` | 573.12 | 8.00 |
| 114 | `cutseg074.mp4` | 581.12 | 0.88 |
| 115 | `v7-c0f48681b1.mp4` | 582.00 | 8.04 |
| 116 | `v7-ae0eba7819.mp4` | 590.04 | 2.64 |
| 117 | `v7-dcb9d83086.mp4` | 592.68 | 5.44 |
| 118 | `v7-2fa97c37a4.mp4` | 598.12 | 3.56 |
| 119 | `v7-ad93cb1ed7.mp4` | 601.68 | 18.00 |
| 120 | `v7-76ff677a61.mp4` | 619.68 | 2.16 |
| 121 | `v7-4a4d31c814.mp4` | 621.84 | 3.40 |
| 122 | `v7-2203af297f.mp4` | 625.24 | 3.68 |
| 123 | `v7-75c10b4e0e.mp4` | 628.92 | 2.28 |
| 124 | `cutseg076.mp4` | 631.20 | 8.88 |
| 125 | `cutseg077.mp4` | 640.08 | 5.12 |
| 126 | `cutseg078.mp4` | 645.20 | 4.20 |
| 127 | `cutseg079.mp4` | 649.40 | 6.32 |
| 128 | `cutseg080.mp4` | 655.72 | 5.52 |
| 129 | `take081-0.mp4` | 661.24 | 6.36 |
| 130 | `take082-0.mp4` | 667.60 | 8.92 |
| 131 | `cutseg083.mp4` | 676.52 | 6.76 |
| 132 | `cutseg084.mp4` | 683.28 | 5.32 |
| 133 | `take085-0.mp4` | 688.60 | 6.20 |
| 134 | `cutseg086.mp4` | 694.80 | 6.04 |
| 135 | `cutseg087.mp4` | 700.84 | 4.64 |
| 136 | `take088-0.mp4` | 705.48 | 9.68 |
| 137 | `cutseg089.mp4` | 715.16 | 3.20 |
| 138 | `take090a-0.mp4` | 718.36 | 7.88 |
| 139 | `take090a-1.mp4` | 726.24 | 5.84 |
| 140 | `take090a-2.mp4` | 732.08 | 7.88 |
| 141 | `take090b-0.mp4` | 739.96 | 12.24 |
| 142 | `cutseg091.mp4` | 752.20 | 4.76 |
| 143 | `take092-0.mp4` | 756.96 | 7.68 |
| 144 | `take092-1.mp4` | 764.64 | 4.72 |
| 145 | `cutseg093.mp4` | 769.36 | 4.48 |
| 146 | `cutseg094.mp4` | 773.84 | 8.80 |
| 147 | `cutseg095.mp4` | 782.64 | 3.80 |
| 148 | `take096a-0.mp4` | 786.44 | 5.96 |
| 149 | `take096a-1.mp4` | 792.40 | 8.04 |
| 150 | `take096b-0.mp4` | 800.44 | 7.40 |
| 151 | `take096b-1.mp4` | 807.84 | 8.48 |
| 152 | `take097a-0.mp4` | 816.32 | 6.08 |
| 153 | `take097a-1.mp4` | 822.40 | 7.68 |
| 154 | `take097a-2.mp4` | 830.08 | 6.96 |
| 155 | `take097a-3.mp4` | 837.04 | 3.84 |
| 156 | `take097b-0.mp4` | 840.88 | 5.76 |
| 157 | `take097b-1.mp4` | 846.64 | 12.60 |
| 158 | `cutseg098.mp4` | 859.24 | 5.08 |
| 159 | `cutseg099.mp4` | 864.32 | 3.52 |
| 160 | `cutseg100.mp4` | 867.84 | 4.92 |
| 161 | `credits.mp4` | 872.76 | 2.20 |

## Clip chèn từ AI khác (im lặng, 1920×1080, 25fps)

| Mã | File | Dài | Vai trò |
|---|---|---|---|
| INS-01 | `INS-01-cap-dat.mp4` | 6,00s | Meme “cạp đất” (người dẫn) |
| INS-02 | `INS-02-tien-nhieu-de-lam-gi.mp4` | 6,00s | Meme “tiền nhiều để làm gì” (người dẫn) |
| INS-03 | `INS-03-khong-hoan-sung-suong.mp4` | 6,00s | Meme “không hoãn sung sướng” (người dẫn) |
| INS-04 | `INS-04-toang-roi-Cassim.mp4` | 6,00s | Meme “toang rồi Cassim” (người dẫn) |
| INS-05 | `INS-05-et-o-et-Morgiana.mp4` | 5,00s | Meme “ét ô ét” (người dẫn) |
| CHIEF-01 | `CHIEF-01-vung-oi-mo-ra.mp4` | 5,00s | Thủ lĩnh hô “Vừng ơi, mở ra! Vào hang!” (thoại nhân vật) |

Prompt nguyên văn tạo 6 clip này: file 04. Cách lồng tiếng/đặt vị trí: file 05, 06
và báo cáo builder v12.
