# Soát hiệu năng dựng video trên máy owner: nghẽn ở đâu, phần cứng nào đang bỏ trống

- **Ngày đo:** 2026-12-16
- **Commit:** `eb76d33e` (không sửa mã; mọi bản vá thử nằm trong bộ đo ngoài kho)
- **Máy đo:** Windows 11, `AMD Ryzen 5 5600G` (6 nhân / 12 luồng), RAM 15,4 GiB (khoảng 8 GiB trống khi đo), `NVIDIA GeForce RTX 3060` 12 GB, NVMe 512 GB (còn 38 GB), Python 3.12.10, OpenCV 5.0.0, Pillow 13.0.0, ffmpeg 9.0.2
- **Video đo:** `VP-040_en` (1080 × 1920, 1.893 khung, 11 cảnh) dựng đủ; `VP-039_en` (1920 × 1080, 15.779 khung, 63 cảnh) lấy mẫu 1/6 số chunk rải đều
- **Giới hạn:** mỗi cấu hình đo một lần; sai khác dưới khoảng 5 % không nên coi là có ý nghĩa.

## 1. Kết luận

Có nghẽn, và nghẽn nằm ở **mã vẽ khung trên CPU**, không ở bộ mã hóa hay ổ đĩa. Khi dựng bằng 5 tiến trình, GPU bận 5 %, NVENC 25 %, CPU 54 %. Năm nguyên nhân dưới đây che nhau theo chuỗi: chỉ sửa một cái thì lợi ít.

| Bản thử (`VP-040`, vẽ + mã hóa, không đệm cảnh) | 5 tiến trình | 8 tiến trình | Điểm ảnh so với bản gốc |
| :--- | :---: | :---: | :--- |
| Hiện trạng | 63,3 s | 56,0 s | — |
| Chỉ chuyển lấy mẫu ảnh sang GPU | 57,2 s | 55,2 s | lệch tối đa 2/255 |
| Sửa bản đồ + lớp tĩnh | 51,7 s | 40,4 s | trùng |
| + trả khung qua bộ nhớ chung | 46,3 s | **33,9 s** | trùng |
| + lấy mẫu ảnh trên GPU | 31,2 s | **28,2 s** | lệch tối đa 2/255 |

| Bản thử (`VP-039`, mẫu 2.632 khung) | 5 tiến trình | 8 tiến trình | RAM trống thấp nhất (5 / 8) |
| :--- | :---: | :---: | :---: |
| Hiện trạng | 110,9 s | không đo | 2,68 GiB / — |
| Các sửa đổi giữ nguyên điểm ảnh | 62,0 s | 57,5 s | 2,25 / **0,39 GiB** |
| + GPU | **51,3 s** | 52,8 s | 2,40 / **0,08 GiB** |

So điểm ảnh: 169 khung của hai video, các sửa đổi "trùng" khớp 169/169 khung (phép so không gồm đường trả khung qua bộ nhớ chung); bản GPU lệch trung bình dưới 0,0001/255.

## 2. Lệnh thật hiện nay

`video-make VP-040_en --quality final --workers 5 --scene-cache on --accept`, đệm cảnh trống: **101,9 s**.

| Pha | Giây | Phần |
| :--- | :---: | :---: |
| Vẽ khung và mã hóa | 74,5 | 73 % |
| Hậu kiểm (bước 4) | 23,0 | 23 % |
| Dựng cảnh, lint, trộn tiếng, kiểm tệp, khác | 4,4 | 4 % |

## 3. Các điểm nghẽn

| ID | Nghẽn | Bằng chứng | Nguyên nhân trong mã |
| :--- | :--- | :--- | :--- |
| PF-1 | Cảnh bản đồ | `SC-S03` có 9 % số khung nhưng chiếm 32,5 trong 66,2 s. 550 ms mỗi khung khi chạy một mình, 845 ms khi 5 tiến trình cùng chạy | `map_relief.py`, `_hatch_land`: `polygon(width > 1)` của Pillow tạo một mặt nạ bằng cả khung cho từng đa giác (khoảng 350 lần mỗi khung); làm mờ cả khung hai lần; `CachedNaturalEarthSource.features` đọc và phân tích lại JSON hai lần mỗi khung |
| PF-2 | `cv2.warpAffine` bậc ba | 47 ms mỗi lần trên một luồng; 45 % thời gian vẽ của `VP-040`, 67 % của `VP-039`. Cùng phép đó trên RTX 3060 (OpenCL, gồm cả tải về) 3,2 ms | `CvCubicSampler`, `CvImageWarper` chỉ chạy CPU |
| PF-3 | Lớp phủ đứng yên vẫn warp cả khung ở mọi khung | Đệm lại: `VP-039` từ 110,9 xuống 72,6 s (nhanh 1,5 lần), điểm ảnh trùng | `ImageLayer.draw` nhánh `transparent` không có đệm khi `motion.moving` là sai |
| PF-4 | Khung đi qua `pickle` và ống | Trần khoảng 164 khung/giây dù 4, 6 hay 8 tiến trình. Bỏ đường này: 40,4 xuống 33,9 s ở 8 tiến trình | `ParallelSceneRenderer` trả `list[bytes]`, 6,2 MB mỗi khung |
| PF-5 | RAM giới hạn số tiến trình ở video dài | Mỗi tiến trình của `VP-039` giữ 1.060 MiB ngay khi khởi động, trong đó ảnh là 740 MiB; khoảng 354 MiB khác là vùng nhớ luồng của OpenBLAS (`OPENBLAS_NUM_THREADS=1`: 371 xuống 18 MiB sau khi nạp numpy) | `restore_picture` gọi `bytes(shm.buf)`: chép riêng, nên bộ nhớ chung không được chia sẻ |
| PF-6 | Hậu kiểm chạy năm lượt ffmpeg nối nhau | `luma` (`signalstats`) 11,0 s; bốn lượt kia 1,3 đến 1,5 s mỗi lượt; hai lượt tiếng còn 0,1 đến 0,3 s nếu thêm `-vn` | `FfmpegMeter._run` |
| PF-7 | Đệm cảnh nhỏ hơn video dài | `VP-039` cần **ước lượng 11,1 GiB** (739 KiB mỗi khung trên mẫu), trần mặc định 8 GiB: khoảng 28 % dữ liệu bị xóa sau mỗi lần dựng dù không sửa gì. Ghi đệm làm lần dựng lạnh chậm thêm 16 % (63,3 lên 73,4 s) | `--scene-cache-gb` mặc định 8. `Ffv1SegmentStore._files` chỉ thấy `*.mkv`, nên tệp `.mkv.part` bỏ dở (356 MB ở `VP-039`) không bao giờ bị dọn |
| PF-8 | Việc nền của Git chiếm ổ đĩa | Một `git fetch` kích hoạt `git maintenance`: ổ C bận 100 %, ghi 6 đến 33 MB/s trong khoảng 16 phút; lúc đó riêng bước dựng cảnh mất hơn 55 s thay vì 3 s. Ứng dụng Claude cũng đang chép worktree cùng lúc, nên không tách được phần của mỗi bên | Kho `.git` 8,5 GB chứa phương tiện |

## 4. Giả thuyết đã bác bỏ

| Giả thuyết | Kết quả đo |
| :--- | :--- |
| Chế độ nguồn `Power saver` bóp xung CPU | Không: CPU giữ 104 % xung gốc (khoảng 4,05 GHz) suốt lúc dựng |
| Ổ đĩa là điểm nghẽn khi máy yên | Không: rảnh trên 95 % |
| NVENC là điểm nghẽn | Không: nhận được 194 khung/giây, đường vẽ hiện chỉ cấp khoảng 30 |
| Windows Defender làm chậm | Không đáng kể trong lúc vẽ: dưới 13 % của một nhân, chỉ tăng khi mở tiến trình mới |
| Thêm tiến trình là đủ | Không: hiện trạng bão hòa ở 8 tiến trình (6 nhân thật); 10 tiến trình không nhanh hơn |

**Chưa kết luận được:** lịch sử `VP-039` dao động 392 đến 1.014 s với cùng số tiến trình. Đệm cảnh trúng một phần giải thích được các lần nhanh; các lần chậm hợp với thiếu RAM hoặc ổ đĩa bị chiếm, nhưng không có số đo của đúng các lần đó.

## 5. Số tiến trình nên dùng ngay (chưa sửa mã)

| Loại video | `--workers` | Lý do |
| :--- | :---: | :--- |
| Ngắn, ít ảnh (`VP-040`) | 8 | 56,0 s so với 63,3 s; có đệm cảnh 65,4 s so với 73,4 s |
| Dài, nhiều ảnh (`VP-039`) | 5 | 8 tiến trình để lại dưới 0,4 GiB RAM trống |

## 6. Đề xuất sửa, theo thứ tự

| Bước | Việc | Đổi điểm ảnh | Rủi ro |
| :--- | :--- | :---: | :--- |
| 1 | PF-1 và PF-3: viền đa giác trong hộp của nó, nhớ GeoJSON, làm mờ theo vùng, đệm lớp phủ tĩnh | Không | Thấp |
| 2 | PF-4 và PF-5: khung trả qua vòng bộ nhớ chung, ảnh đọc không chép, giới hạn luồng OpenBLAS | Không | Trung bình: vòng đời bộ nhớ chung khi lỗi hay dừng giữa chừng |
| 3 | PF-6, PF-7: gộp hay chạy song song các lượt đo, `-vn`, dọn `.part`, trần đệm theo video | Không | Thấp |
| 4 | Số tiến trình mặc định tính theo nhân thật và RAM trống; `USAGE.md` ghi "số nhân trừ một" nhưng mã giới hạn ở 4 | Không | Thấp |
| 5 | PF-2: bộ lấy mẫu và bộ warp OpenCL, tự lùi về CPU theo D-116 | Có, tối đa 2/255 | Cần owner duyệt vì D-146 chốt bộ lấy mẫu chuẩn của bản final |

Sau cả năm bước GPU vẫn chỉ bận khoảng 20 % vì phần ghép lớp và vẽ chữ dùng Pillow trên CPU. Dùng hết GPU đòi hỏi viết lại việc ghép lớp của toàn bộ hiệu ứng; chưa nên làm trước khi đo lại sau bước 5.

## 7. Đo lại sau `EPIC-052A` (2026-12-18, máy khác máy owner)

- **Máy đo:** Linux, `4` nhân (x86_64), RAM 15 GiB, không có GPU; Python 3.13, Pillow 13.0.0. **Không phải máy của mục đầu**: so được trước/sau trên cùng máy này, không so được với cột "hôm nay" của `EPIC-052` mục 2.
- **Lệnh:** `python -m vidkit video-bench <VP-040_en> --profile-only --every-k 6` (một tiến trình, `316` khung lấy mẫu), mã ở commit cha và mã sau `EPIC-052A`. Mỗi cấu hình đo một lần.

| Lớp | Trước (ms mỗi lần gọi) | Sau, ba lần đo (ms) | Tỉ lệ |
| :--- | :---: | :---: | :---: |
| `MapPlate` | 342,3 | 227,7 (bản ô x-y) · 230,9 và 316,4 (bản dải hàng, hai lần chạy liền nhau) | 0,67 đến 0,92 |
| `ImageLayer` | 29,4 | 8,2 · 7,8 · 10,3 | 0,27 đến 0,35 |
| Một khung (mọi lớp) | 49,0 | 36,3 · 37,8 · 46,4 | 0,74 đến 0,95 |

Máy này dao động `±20 %` giữa hai lần đo liền nhau (`MapPlate` `230,9` và `316,4` cho cùng một mã), nên chỉ `ImageLayer` (giảm gấp `3` lần trở lên) là chắc chắn; phần `MapPlate` giảm khoảng `8 %` đến `33 %`, chưa kết luận hơn được. Rà soát độc lập tìm ra rằng cắt ô theo cả x lẫn y làm lệch một điểm ảnh ở khoảng `0,3 %` đa giác ngẫu nhiên (Pillow vẽ viền dày không giống nhau sau khi dịch theo x từ `47` điểm ảnh); mã nay cắt **dải hàng** đủ bề rộng (`20 000` đa giác ngẫu nhiên khớp byte), rẻ hơn ô nhưng vẫn bỏ được khoảng `3/4` diện tích mặt nạ khung.

- **Điểm ảnh:** băm SHA-256 (cả hai bản ô và dải hàng) của `63/63` khung của `VP-040_en` (bước `30`) và `30/30` khung của `VP-041_en` (bước `60`) trùng với mã ở commit cha. `VP-039_en` **không dựng được trên máy này** (ffmpeg `6.1.1` không nhận tuỳ chọn `-/filter` mà bước trộn tiếng dùng), nên băm của nó chưa lấy; phải lấy trên máy owner.
- **Cảnh `SC-S03`:** khung chậm nhất đo `279 ms` sau sửa. Mục tiêu `<= 290 ms` của `EPIC-052A` là số trên máy owner (hôm nay `550 ms`); tỉ lệ ở đây (`MapPlate` `0,67`) chưa bằng tỉ lệ bản thử (`~0,5`). Phần còn lại của `MapPlate` là vẽ đa giác và ghép lớp (`_hatch_land` `~150 ms`, làm mờ `~27 ms`); chưa tối ưu thêm.
