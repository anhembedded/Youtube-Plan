# Đo RAM theo pha khi dựng `VP-022_en --quality preview` (EPIC-028F)

- **Ngày đo:** 2026-11-29
- **Commit:** `6baa85d2`
- **Máy đo:** Windows 11, CPU `AMD Ryzen 5 5600G with Radeon Graphics` (6 nhân / 12 luồng), RAM `15,37 GiB` (`16.119.576 KiB`), GPU `NVIDIA GeForce RTX 3060` + `AMD Radeon(TM) Graphics`
- **Nền RAM trước khi chạy:** `9,07 GiB` trống (`6,30 GiB` đang dùng, `41,0 %`)
- **Lệnh đo:** `.\vidkit.cmd video-build Docs/Niches/AMN-8_Museum-Object-Stories/Videos/silk-road-persia-tang-nara-2026/produce/VP-022_en --quality preview`
- **Cách lấy mẫu:** Vòng lặp PowerShell đọc `Win32_OperatingSystem` và tổng `WorkingSet64` / `PrivateMemorySize64` của các tiến trình `python`, `node`, `chrome`, `chrome-headless-shell`, `ffmpeg` mỗi `1.000 ms`, ghép theo mốc thời gian từng pha trong log `video-build`.

## 1. Lần dựng đệm lạnh (Cold cache — `222,58 s`)

| Pha | Thời gian (s) | Đỉnh RAM toàn máy (GiB) | Đỉnh RAM toàn máy (%) | Đỉnh Working Set tiến trình con (GiB) | Đỉnh Private tiến trình con (GiB) | Số mẫu |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `scene build` + `lint` + `audio mix` | 20,02 | 8,06 | 52,4 % | 1,33 | 1,68 | 18 |
| `motion render` (28 chuỗi Remotion) | 172,40 | 8,33 | 54,2 % | 2,31 | 2,14 | 159 |
| `render and encode` (4.901 khung) | 30,13 | **10,64** | **69,2 %** | **4,08** | **5,24** | 27 |
| `file probe checks` | 0,04 | 6,54 | 42,5 % | 0,00 | 0,00 | 1 |
| **Cả lần dựng** | **222,58** | **10,64** | **69,2 %** | **4,08** | **5,24** | **204** |

## 2. Lần dựng đệm ấm (Warm cache — `49,41 s`)

| Pha | Thời gian (s) | Đỉnh RAM toàn máy (GiB) | Đỉnh RAM toàn máy (%) | Đỉnh Working Set tiến trình con (GiB) | Đỉnh Private tiến trình con (GiB) | Số mẫu |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `scene build` + `lint` + `audio mix` | 19,18 | 8,16 | 53,1 % | 1,61 | 1,95 | 18 |
| `motion render` (đệm ấm) | 0,85 | 7,20 | 46,8 % | 0,66 | 1,03 | 1 |
| `render and encode` (4.901 khung) | 29,34 | **10,57** | **68,8 %** | **4,07** | **5,23** | 27 |
| `file probe checks` | 0,04 | 6,15 | 40,0 % | 0,00 | 0,00 | 1 |
| **Cả lần dựng** | **49,41** | **10,57** | **68,8 %** | **4,07** | **5,23** | **45** |

## 3. Kết luận

Pha **`render and encode`** (dựng khung song song trên các worker Python và mã hóa `ffmpeg`) giữ đỉnh RAM ở cả hai lần dựng (`10,64 GiB` / `69,2 %` toàn máy; `4,08 GiB` working set / `5,24 GiB` private cho các tiến trình con), cao gần gấp đôi đỉnh pha `motion render` (`2,31 GiB` working set).
