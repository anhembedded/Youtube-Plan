# Bản final 1080p của `VP-022_en` và đệm đoạn khung không suy hao (EPIC-033A)

- **Ngày đo:** 2026-11-29
- **Commit:** `3e4c3928` (cộng task B, không đổi đường dựng)
- **Máy đo:** Windows 11, CPU `AMD Ryzen 5 5600G` (6 nhân / 12 luồng), RAM `15,37 GiB`, GPU `NVIDIA GeForce RTX 3060`, Python 3.12.10, ffmpeg `9.0.2-essentials_build-www.gyan.dev` (có `libx264rgb`, `ffv1`)
- **Lệnh dựng:** `python -m vidkit video-build <VP-022_en> --quality final --motion-cache-gb 60`, trong một worktree với bản chép đệm chuyển động của checkout chính. Bộ mã hóa `h264_nvenc`, bộ lấy mẫu `CvCubicSampler`.
- **Video:** 1920 × 1080, 30 khung/giây, 14.702 khung, 24 cảnh.
- Mỗi lệnh đo một lần; không lấy trung bình nhiều lần.

## 1. Bảng pha

| Pha (giây) | Đệm chuyển động lạnh | Đệm chuyển động ấm |
| :--- | :---: | :---: |
| `scene build` | 4,76 | 4,37 |
| `lint` | 3,70 | 3,77 |
| `audio mix` | 14,51 | 14,42 |
| `motion render` (28 chuỗi) | 1.350,38 | 4,23 |
| `render and encode` | 411,17 | **353,23** |
| `file probe checks` | 0,11 | 0,07 |
| **Cả lần dựng** | 1.784,64 | **380,09** |

Ở bản ấm, vẽ khung và mã hóa chiếm 93 % thời gian (24 ms mỗi khung, 11 tiến trình).

`video-bench --profile-only --every-k 30`: 48,5 ms vẽ một khung trên một tiến trình (cộng 5,5 ms chuyển sang RGB); lớp tốn nhất là `FootageLayer` (60 % thời gian lớp), rồi `SubtitleLayer` (23 %).

## 2. Đoạn đệm không suy hao

300 khung **vẽ thật** từ ba cảnh, mã hóa bằng lệnh D-188 §3.2 (`libx264rgb -qp 0 -preset veryfast`, `.nut`):

| Cảnh | Kích thước (MiB) | KiB mỗi khung | Ghi (s) | Đọc (s) | Đúng byte và đủ 300 khung |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `SC-2` | 260,4 | 889 | 3,13 | 3,36 | Có |
| `SC-13` | 147,9 | 505 | 2,30 | 2,83 | Có |
| `SC-22` | 245,0 | 836 | 3,04 | 3,12 | Có |

- Đệm cả video: **ước lượng 10,4 GiB** (trung bình), 12,5 GiB nếu mọi cảnh như cảnh nặng nhất.
- Đếm khung bằng `ffprobe -count_packets` (không giải mã) mất 0,56 s cho một đoạn.
- Đường dùng đệm, đo thật trên 2.700 khung (ba đoạn đọc ba lần): chỉ giải mã **9,60 ms/khung**; giải mã rồi đưa vào bộ mã hóa thật (`h264_nvenc`) **12,08 ms/khung**. Tệp đệm đã nằm trong bộ nhớ đệm của hệ điều hành, nên số này thiên về lạc quan.

## 3. Cổng D-188 §3.6

| Điều kiện | Ngưỡng | Kết quả | Đạt |
| :--- | :---: | :---: | :---: |
| Thời gian vẽ khung và mã hóa bản final | ≥ 60 s | 353,2 s | Đạt |
| Tiết kiệm khi sửa một beat, so với pha vẽ và mã hóa | ≥ 50 % | **ước lượng 38 đến 45 %** | **Không đạt** |
| Đệm cả video | ≤ 25 GiB | ước lượng 10,4 đến 12,5 GiB | Đạt |
| `libx264rgb` đọc lại đúng byte, đủ khung | Có | Có (3/3) | Đạt |

Cách ước lượng dòng thứ hai (một beat trung bình 613 khung):

| Phần | Giây (ước lượng) |
| :--- | :---: |
| Đọc đệm và mã hóa 14.702 khung (12,08 ms/khung, đo trên ba đoạn rồi nhân) | 178 |
| Vẽ lại beat đã sửa (613 khung × 24 ms) | 15 |
| Kiểm số khung mọi đoạn trước khi dùng (khoảng 47 đoạn × 0,56 s) | khoảng 26 (0 nếu bỏ kiểm trước) |
| **Tổng** | **193 đến 219** |
| So với 353 s | tiết kiệm **38 đến 45 %** |

Ngay cả khi mọi việc phụ bằng 0, phần đọc đệm và mã hóa (178 s) đã bằng 50,4 % của 353 s. Muốn đạt 50 % cần khoảng 11,0 ms mỗi khung so với 12,08 đo được (nhanh hơn chừng 9 %), mà con số 12,08 chỉ ngoại suy từ 2.700 khung. Bảng này chưa tính thời gian mở nhóm tiến trình, ghi đệm và vẽ lại vùng chuyển cảnh (đều làm giảm tiết kiệm thêm).

## 4. Hướng có thể đổi kết quả (chưa đo)
Đường dùng đệm bị giới hạn bởi **một** tiến trình giải mã chạy lần lượt (9,6 ms/khung). Giải mã sẵn nhiều đoạn song song, hoặc dùng định dạng đệm giải mã nhanh hơn (tốn đĩa hơn), có thể đưa đường này về gần tốc độ bộ mã hóa. Đây là thiết kế khác với D-188 §3.4 và cần đo trước khi quyết.

## 5. Số của hai script đo, chép lại từ đầu ra (một lần chạy, ngày 2026-11-29; không lưu tệp nhật ký riêng)
```text
SC-2  300 frames, read back 300, identical true, 273062399 bytes, draw 13.47 s, write 3.13 s, read 3.36 s
SC-13 300 frames, read back 300, identical true, 155089730 bytes, draw 11.12 s, write 2.30 s, read 2.83 s
SC-22 300 frames, read back 300, identical true, 256938617 bytes, draw 5.97 s, write 3.04 s, read 3.12 s
ffprobe -count_packets on seg_1.nut: 300, 0.557 s
decode only: 2700 frames in 25.93 s = 9.60 ms per frame
decode + encode (h264_nvenc): 2700 frames in 32.63 s = 12.08 ms per frame
```
