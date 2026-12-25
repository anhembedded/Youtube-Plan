# EPIC-054F — Hiệu chỉnh hạt và practical light sau encode

**Status:** 🟡 In progress  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Blocked — Chờ kết quả phụ thuộc và khóa đầu vào trước khi giao thực thi.  
**Risk:** 🟡  
**Size:** M  
**Epic:** [EPIC-054](../README.md)  
**Depends on:** [EPIC-054B](../completed/EPIC-054B_design-contract.md), [EPIC-054D](EPIC-054D_depth-compositor.md)

## 1. Context and problem

Mục tiêu và điều kiện nghiệm thu nằm ở [đánh giá spec](../../../../Docs/Project-Management/Initiation-phase/De-risk/Vidkit-Cinematic-25D-Spec-Assessment.md). Task này phụ trách EPIC-054 AC3.

### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| [SRC-692](../../../../Docs/Evidence/SRC-692.txt) | §4, §8–9 | Authoritative cho yêu cầu, Reference cho phép đo chưa tái lập | Spec owner gửi |

### 1.4 Scope

- **In-scope:** Dùng preset seed cố định, dịch subpixel và wrap liên tục. So sánh A/B cùng frame/encode; thử glow và flicker khi có đèn thực cảnh, tránh mặt, tay, vật chứng, chữ và safe areas.
- **Invariants to preserve:** Timeline cũ dùng đường mặc định hiện có. Kịch bản, take, storyboard và nhạc/tiếng ending đọc từ các nguồn đã khóa. Chỉ công bố số đo khi có file và phương pháp đối chiếu.
- **Out-of-scope:** Dựng cả phim, chuyển Drive và phát hành.

## 3. Acceptance criteria

- [ ] 1. EPIC-054 AC3. Contact sheet 480p CRF28 và 720p CRF23 cho hook/mưa/cưới. Có phép đo vùng hiệu ứng và so VP-906, cùng đánh giá khi xem động ở tốc độ thật.

## 4. Approach

### 4.1 Selected solution

Phương án dự kiến theo phạm vi trên. Khóa thiết kế, file/symbol, test command và nhánh xử lý ngoại lệ sau khi phụ thuộc hoàn tất.

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | Đầu ra task phụ thuộc và phần spec dẫn ở §1.3 | Dùng preset seed cố định, dịch subpixel và wrap liên tục. So sánh A/B cùng frame/encode; thử glow và flicker khi có đèn thực cảnh, tránh mặt, tay, vật chứng, chữ và safe areas. | Preset opt-in, fixture hiệu ứng và contact sheet sau encode |

### 4.3 Conditional handling and stop conditions

Khi thiếu nguồn chuẩn, tách phần phép thử synthetic có thể làm khỏi tiêu chí video thật còn mở. Báo lỗi thiết kế và cập nhật hợp đồng trước khi đổi cách triển khai.

## 5. Output

Preset opt-in, fixture hiệu ứng và contact sheet sau encode.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu tiêu chí §3 với bộ phép thử và file/hash đã chốt bởi nhiệm vụ upstream. | Có bằng chứng tái lập cho tiêu chí EPIC-054 AC3. | Not done | Not done |

- **Independent review:** Lượt 1 `REVISE` — đã sửa `RGBa` blur, seam `BICUBIC` ở `particle_frame`, và tách `_particle_index` để `CinematicFullbleedFactory.make` dưới 40 dòng.

## Resume

- **Đã làm:** sửa mất sáng `f^2` (`RGBa` blur) và seam biên `BICUBIC` ở `cinematic_particles.py`; `test_classes.py` và `test_scene_key_catalogue.py` đều xanh.
- **Còn thiếu (từ rà độc lập F):** định tuyến mọi `FOREGROUNDS` mặc định qua `particle_tile`/`particle_frame` (bỏ sprite cũ mờ `max RGB=6..11`), phân biệt preset `warm-bokeh`/`candle-bokeh`/`dust`/`mist`, làm mềm mép `exclusions`, và tạo contact sheet sau encode `480p CRF28` + `720p CRF23` kèm metric vùng hiệu ứng.
- **Bước tiếp:** calibrate default presets + render contact sheet 480p/720p, rồi rà độc lập lượt 2.

