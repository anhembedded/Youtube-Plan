# Mốc số đo chuẩn hóa `vidkit` (2026-11 Baseline)

**Trạng thái:** v1.0 (2026-11-18, thiết lập ở [EPIC-016A](../../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/incomplete/EPIC-016A_benchmark-command-and-baseline.md), theo [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)).  
**Lệnh đo chuẩn:** `vidkit bench <thư mục dự án>` (hoặc `vidkit video-bench`).  
**Cơ chế đo:** Lớp bọc đo đếm `TimedLayer` tiêm qua `SceneInstrumenter`, không ghi tệp rác vào thư mục dự án, không đổi điểm ảnh (CR-1, CR-4).

---

## 1. Môi trường đo

1. **Máy đám mây Linux (Mốc soát xét 2026-11-17):**
   - 4 vCPU, 15 GB RAM, không card đồ họa rời.
   - Python 3.13, Pillow 12.3.0, ffmpeg 6.1.1 (`libx264`).
   - Nguồn dữ liệu: [Soát xét thiết kế & tốc độ 2026-11](../reviews/2026-11_design-and-performance.md) mục 2.

2. **Máy thử nghiệm Windows (Mốc thực tế 2026-11-18):**
   - Intel Core i7 / 8 logic cores, Windows 11.
   - Python 3.12, Pillow 12.x, ffmpeg (`h264_qsv` / `libx264`).

---

## 2. Bảng số đo: Dự án mẫu `VP-901_en` ở khổ thật 1080 × 1920, 30 fps (702 khung hình, 23.4 s)

Lệnh chạy:
```bash
vidkit bench tools/vidkit/examples/sample-video/Docs/Niches/DEMO_Sample/Videos/hello-object-2026/produce/VP-901_en --repo tools/vidkit/examples/sample-video --override-size 1080x1920 --override-fps 30 --workers 4
```

### 2.1 Vẽ một tiến trình & chuyển đổi byte

| Hạng mục | Máy đám mây (2026-11-17) | Máy đo thực tế (2026-11-18) | Giải thích độ lệch |
| :--- | :---: | :---: | :--- |
| **Vẽ khung trung bình (`scene.frame`)** | 136.4 ms / khung | 133.0 ms / khung | Lệch dưới 2.5 %; cấu trúc vi xử lý và xung nhịp đơn nhân tương đương |
| **Đổi khung sang RGB byte (`tobytes`)** | 6.0 ms / khung | 6.3 ms / khung | Khớp thực tế; chi phí copy ~6.2 MB pixel buffer trong RAM |
| **`InfoCard` (`info-card`, 09, 10)** | 93.4 ms / lần gọi (37.2 %) | 91.3 ms / lần gọi (23.2 %) | Lớp nặng nhất do làm mờ `GaussianBlur` nền thẻ trên toàn khung hình |
| **`SplitCompare` (`split-compare`)** | 80.0 ms / lần gọi (21.0 %) | 71.1 ms / lần gọi (19.1 %) | Chi phí lấy mẫu ảnh `resize` Lanczos |
| **`ImageLayer` (`micro-push`)** | 69.4 ms / lần gọi (19.8 %) | 65.2 ms / lần gọi (19.1 %) | Chi phí lấy mẫu ảnh `resize` Lanczos |
| **`PanTiltReveal` (`pan-and-tilt-reveal`)** | 56.1 ms / lần gọi (12.7 %) | 51.1 ms / lần gọi (11.9 %) | Crop và lấy mẫu ảnh |
| **`Spotlight` (`spotlight`)** | 33.0 ms / lần gọi (3.5 %) | 38.2 ms / lần gọi (4.1 %) | Mặt nạ quầng sáng |
| **`Timeline` (`timeline`)** | 44.8 ms / lần gọi (3.3 %) | 43.0 ms / lần gọi (3.2 %) | Vẽ thanh thời gian |
| **`SubtitleLayer` (`subtitles`)** | 3.1 ms / lần gọi (2.4 %) | 3.4 ms / lần gọi (2.7 %) | Đệm chữ đã tối ưu từ EPIC-014A |

### 2.2 Dựng đa tiến trình (`video-build`)

| Số tiến trình | Thời gian (s) | ms / khung | FPS | Tăng tốc (Speedup) | Hiệu suất (Efficiency) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1 worker | 83.64 s | 119.1 ms | 8.4 fps | 1.00x | 100.0 % |
| 4 workers | 38.15 s | 54.3 ms | 18.4 fps | 2.19x | 54.8 % |

---

## 3. Bảng số đo: Video thật `VP-001_en` (1080 × 1920, 30 fps, 2175 khung hình, 72.5 s)

Lệnh chạy:
```bash
vidkit bench Docs/Niches/AMN-8_Museum-Object-Stories/Videos/dong-son-short-sword-2026/produce/VP-001_en --every-k 6 --workers 4
```

### 3.1 Vẽ một tiến trình & phân rã lớp

| Lớp hiệu ứng | Lần gọi | Tổng thời gian (s) | ms / lần gọi | % thời gian vẽ |
| :--- | :---: | :---: | :---: | :---: |
| `PanTiltReveal` | 294 | 15.179 s | 51.6 ms | 45.0 % |
| `SplitCompare` | 76 | 9.241 s | 121.6 ms | 27.4 % |
| `SubtitleLayer` | 381 | 2.857 s | 7.5 ms | 8.5 % |
| `ImageLayer` | 26 | 1.925 s | 74.0 ms | 5.7 % |
| `Timeline` | 31 | 1.331 s | 43.0 ms | 3.9 % |
| `MapJourney` | 17 | 1.177 s | 69.3 ms | 3.5 % |
| `Spotlight` | 18 | 0.634 s | 35.2 ms | 1.9 % |
| `InfoCard` | 73 | 0.499 s | 6.8 ms | 1.5 % |
| `Loupe` | 21 | 0.309 s | 14.7 ms | 0.9 % |
| `TwoLayerCard` | 21 | 0.219 s | 10.4 ms | 0.6 % |
| `QuestionCard` | 24 | 0.173 s | 7.2 ms | 0.5 % |
| `SourceLineLayer` | 381 | 0.159 s | 0.4 ms | 0.5 % |
| `TextLayer` | 88 | 0.059 s | 0.7 ms | 0.2 % |
| **Tổng vẽ khung (`scene.frame`)** | **363 (mẫu)** | **34.185 s** | **94.2 ms** | **100.0 %** |
| **Đổi RGB sang Bytes** | **363 (mẫu)** | **1.623 s** | **4.5 ms** | — |

### 3.2 Dựng đa tiến trình (`video-build`)

| Số tiến trình | Thời gian (s) | ms / khung | FPS | Tăng tốc (Speedup) | Hiệu suất | Parent CPU % |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 worker | 210.72 s | 96.9 ms | 10.3 fps | 1.00x | 100.0 % | 12.1 % |
| 4 workers | 109.53 s | 50.4 ms | 19.9 fps | 1.92x | 48.1 % | 2.6 % |

---

## 4. Nhận định mốc số đo & Cơ sở tối ưu hóa cho các task kế tiếp

1. **Điểm nghẽn lớn nhất của vẽ đơn tiến trình:**
   - Lấy mẫu ảnh (`PanTiltReveal`, `SplitCompare`, `ImageLayer`): chiếm tới **78.1 %** thời gian vẽ trên `VP-001_en` và **50.1 %** trên dự án mẫu. Sẽ được giải quyết căn cơ tại [EPIC-016I](incomplete/EPIC-016I_one-reference-sampler.md) (bộ lấy mẫu chuẩn, tránh lấy mẫu thừa) và [EPIC-016J](incomplete/EPIC-016J_draft-render-size.md) (bản nháp khổ nhỏ).
   - Thẻ và thành phần đứng yên (`InfoCard` tốn tới ~91 ms/lần gọi): sẽ được giải quyết tại [EPIC-016H](incomplete/EPIC-016H_cache-static-content.md) (đệm nội dung đứng yên, vẽ một lần thay vì vẽ lại mỗi khung).
2. **Điểm nghẽn đa tiến trình (IPC & Scaling):**
   - 4 workers chỉ đạt speedup ~1.9x đến 2.2x (hiệu suất ~48–55 %). Nguyên nhân chính là overhead chuyển byte khung 6.2 MB qua `pickle`/IPC và serialization. Sẽ được tái cấu trúc triệt để tại [EPIC-016F](incomplete/EPIC-016F_parallel-render-inside-contracts.md).

---

## 5. Kết quả sau EPIC-016H (Đệm nội dung tĩnh & làm mờ theo vùng, 2026-11-19)

Đo trên cùng máy Windows (Intel Core i7, 8 nhân logic, Python 3.12) với `--profile-only --every-k 6` ở `1080 × 1920`:

### 5.1 So sánh trên `VP-901` và `VP-001` (ms / lần gọi)

| Lớp hiệu ứng | `VP-901` Trước | `VP-901` Sau | `VP-001` Trước | `VP-001` Sau |
| :--- | :---: | :---: | :---: | :---: |
| `InfoCard` | 143.0 ms | **2.4 ms** | 12.8 ms | **2.1 ms** |
| `TwoLayerCard` | 145.6 ms | **11.3 ms** | 18.3 ms | **5.4 ms** |
| `QuestionCard` | — | — | 16.6 ms | **2.4 ms** |
| `Timeline` | 48.3 ms | **23.5 ms** | 59.2 ms | **15.5 ms** |
| `Spotlight` | 33.8 ms | **28.4 ms** | 56.6 ms | **24.1 ms** |
| `MapJourney` | — | — | 132.6 ms | **7.0 ms** |
| `Loupe` | — | — | 34.2 ms | **9.4 ms** |
| `SubtitleLayer` | 6.3 ms | **3.6 ms** | 10.4 ms | **5.2 ms** |
| **Tổng vẽ khung (`scene.frame`)** | **195.4 ms** | **71.4 ms** | **173.8 ms** | **81.0 ms** |

### 5.2 Đo riêng từng hiệu ứng ở trạng thái tĩnh (1080 × 1920, khung đầu vs khung đệm)

| Hiệu ứng | Khung đầu (Cold) | Khung đệm (Warm) |
| :--- | :---: | :---: |
| `InfoCard(Panel)` | 11.90 ms | **0.62 ms** |
| `InfoCard(Label)` | 1.98 ms | **0.62 ms** |
| `SourceTag` | 1.91 ms | **0.38 ms** |
| `Dateline` | 1.51 ms | **0.25 ms** |
| `ObjectCaption` | 3.79 ms | **0.13 ms** |
| `MiniMap(view)` | 5.28 ms | **0.81 ms** |
| `EndCard` | 7.03 ms | **1.85 ms** |
| `RulerTimeline` | 12.75 ms | **7.25 ms** |
| `MapPlate` | 22.23 ms | **8.03 ms** |
| `MapJourney` | 10.38 ms | **9.80 ms** |
| `Loupe` | 18.22 ms | **8.57 ms** |
| `Timeline` | 19.90 ms | **12.56 ms** |

---

## 6. Kết quả phần việc không chờ (Tiêu chí 4 & 5 của EPIC-016I, 2026-11-19)

1. **Bỏ `.convert("RGBA")` thừa trong `PaddedLanczosSampler` (Tiêu chí 4):**
   - Đo microbenchmark trên ảnh mẫu `S1_motion-canvas-editor.jpg` (`1600 × 1000` → `1080 × 1920`, `N = 50`): **40.97 ms/lần gọi** khi trả `ImagePatch` RGB đục (`opaque=True`), so với **62.10 ms/lần gọi** khi ép `.convert("RGBA")` (tiết kiệm **~21.14 ms/lần gọi**, **0 bytes sai khác** khi chuyển sang RGBA).
   - Sau khi cài `opencv-python 5.1.0.95` + `numpy 2.5.5` (Tiêu chí 1 & D-146):
     - Ảnh `VA-08_dong-son-miniature-drum-met-2000.284.57.jpg` (`3402 × 2560 → 1080 × 1920`, `N = 50`): Pillow LANCZOS **37.91 ms/lần**, OpenCV `INTER_CUBIC` (`CvCubicSampler`) **14.28 ms/lần** (nhanh gấp 2.65×; lệch `max=42`, `mean=2.29`), OpenCV `INTER_LANCZOS4` (`CvLanczos4Sampler`) **67.38 ms/lần** (chậm hơn Pillow 1.78×; lệch `max=40`, `mean=2.24`).
     - Ảnh cuộn `VA-01_kangxi-scroll3-1979.5-full-scroll-full-res.jpg` (`56250 × 2858 → 1080 × 1920`, `N = 50`): Pillow LANCZOS **233.48 ms/lần**, OpenCV `INTER_CUBIC` **8.19 ms/lần** (nhanh gấp 28.5×), OpenCV `INTER_LANCZOS4` **21.02 ms/lần**.
     - `vidkit bench --profile-only --every-k 6` với `CvCubicSampler`: `VP-001_en` giảm từ **120.2 ms/khung** xuống **59.2 ms/khung** (`PanTiltReveal` 24.9 ms, `SplitCompare` 57.2 ms, `ImageLayer` 12.3 ms); `VP-901_en` giảm từ **129.4 ms/khung** xuống **40.5 ms/khung** (`SplitCompare` 23.5 ms, `ImageLayer` 12.9 ms, `PanTiltReveal` 10.9 ms).
     - Owner chọn **OPT-D** ([D-146](../../../../Docs/Decisions/D-146_vidkit-reference-sampler-opencv-cubic.md)): `CvCubicSampler` (`cv2.INTER_CUBIC`) là bộ lấy mẫu chuẩn cho cả bản nháp lẫn bản cuối.
2. **`FootageLayer` (`footage-clip`) không làm bẩn `ImageSampler._cache` (Tiêu chí 5):**
   - `FootageLayer` gọi `sampler.sample_uncached(...)` và truyền thẳng khung RGB (hoặc RGBA) vào `Picture` không qua `RGB -> RGBA -> RGB`.
   - Kiểm chứng với 30 khung `1080p → 1080×1920`: `ImageSampler._cache` giữ nguyên kích thước trước đó (`cache_len = 2`, 0 mục mới chèn thêm).
3. **Đo `vidkit bench --profile-only --every-k 6` ở `1080 × 1920` sau sửa (2026-11-19):**
   - `VP-901_en`: `Total Frame Draw` **129.4 ms/khung** (`ImageLayer` 102.7 ms, `SplitCompare` 110.1 ms, `PanTiltReveal` 77.3 ms, `InfoCard` 4.7 ms).
   - `VP-001_en`: `Total Frame Draw` **120.2 ms/khung** (`PanTiltReveal` 72.9 ms, `SplitCompare` 162.6 ms, `ImageLayer` 134.2 ms, `InfoCard` 2.8 ms). *(Lưu ý: độ trễ tổng phụ thuộc tải CPU nền trên máy Windows tại thời điểm đo; phần `ImageSampler` vẫn chiếm >75 % thời gian vẽ đơn tiến trình, xác nhận nhu cầu giải quyết Tiêu chí 1–3 và EPIC-016J).*

---

## 7. Kết quả EPIC-016J (`--draft-scale 0.5`, 2026-11-19)

Đo `video-build --workers 4` trên cùng máy Windows (`CvCubicSampler`, `h264_qsv`) ở khổ mặc định (`1.0`) so với nửa khổ (`--draft-scale 0.5`):

| Dự án | Khổ mặc định (`1.0`) | Nửa khổ (`--draft-scale 0.5`) | Tăng tốc |
| :--- | :--- | :--- | :---: |
| **`VP-901_en`** (351 khung) | `540×960`: render **6.52 s** (18 ms/khung), tổng **8.91 s** | `270×480`: render **3.05 s** (8 ms/khung), tổng **4.90 s** | **1.8× tổng** (**2.1× render**) |
| **`VP-001_en`** (2175 khung) | `1080×1920`: render **114.86 s** (53 ms/khung), tổng **120.72 s** | `540×960`: render **25.59 s** (12 ms/khung), tổng **30.69 s** | **3.9× tổng** (**4.5× render**) |
