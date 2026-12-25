# EPIC-054E — Tạo và kiểm ba bộ layer hero

**Status:** 🟡 In progress  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Blocked — Chờ kết quả phụ thuộc và khóa đầu vào trước khi giao thực thi.  
**Risk:** 🔴  
**Size:** L  
**Epic:** [EPIC-054](../README.md)  
**Depends on:** [EPIC-054B](../completed/EPIC-054B_design-contract.md), [EPIC-054D](EPIC-054D_depth-compositor.md)

## 1. Context and problem

Mục tiêu và điều kiện nghiệm thu nằm ở [đánh giá spec](../../../../Docs/Project-Management/Initiation-phase/De-risk/Vidkit-Cinematic-25D-Spec-Assessment.md). Task này phụ trách EPIC-054 AC3.

### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| [SRC-692](../../../../Docs/Evidence/SRC-692.txt) | §2, §8–9 | Authoritative cho yêu cầu, Reference cho phép đo chưa tái lập | Spec owner gửi |

### 1.4 Scope

- **In-scope:** Tái dùng video-cutout và nhóm matting, giữ mode hiện vật. Làm đầu ra cùng hệ tọa độ master, mask chỉnh tay, background plate đã lấp, FG tùy shot, layer report/sheet. Kiểm các chế độ fill theo kết quả thiết kế và RAM máy.
- **Invariants to preserve:** Timeline cũ dùng đường mặc định hiện có. Kịch bản, take, storyboard và nhạc/tiếng ending đọc từ các nguồn đã khóa. Chỉ công bố số đo khi có file và phương pháp đối chiếu.
- **Out-of-scope:** Dựng cả phim, chuyển Drive và phát hành.

## 3. Acceptance criteria

- [ ] 1. EPIC-054 AC3. Hook, mưa, cưới có bộ layer tái lập và sheet tối/checker. Ở cực trị không lộ bóng ma hoặc mép giả. Trường hợp rớt ghi rõ fallback một plate và còn mở tiêu chí chiều sâu của shot.

## 4. Approach

### 4.1 Selected solution

Phương án dự kiến theo phạm vi trên. Khóa thiết kế, file/symbol, test command và nhánh xử lý ngoại lệ sau khi phụ thuộc hoàn tất.

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | Đầu ra task phụ thuộc và phần spec dẫn ở §1.3 | Tái dùng video-cutout và nhóm matting, giữ mode hiện vật. Làm đầu ra cùng hệ tọa độ master, mask chỉnh tay, background plate đã lấp, FG tùy shot, layer report/sheet. Kiểm các chế độ fill theo kết quả thiết kế và RAM máy. | Layer assets dưới khu thử nghiệm AMN-16, report và contact sheet |

### 4.3 Conditional handling and stop conditions

Khi thiếu nguồn chuẩn, tách phần phép thử synthetic có thể làm khỏi tiêu chí video thật còn mở. Báo lỗi thiết kế và cập nhật hợp đồng trước khi đổi cách triển khai.

## 5. Output

Layer assets dưới khu thử nghiệm AMN-16, report và contact sheet.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu tiêu chí §3 với bộ phép thử và file/hash đã chốt bởi nhiệm vụ upstream. | Có bằng chứng tái lập cho tiêu chí EPIC-054 AC3. | Not done | Not done |

- **Independent review:** Lượt 1 `REVISE` — đã thêm `__all__` và dilate mask `MaxFilter(5)` trước `cv2.inpaint`.

## Resume

- **Đã làm:** `aligned_cutout.py`, `background_fill.py`, `video-cutout --manual-mask` / `--background-fill`; thêm `__all__` và dilate mask cho `opencv-inpaint`.
- **Còn thiếu (từ rà độc lập E):** cho `make_layers.py` xuất sheet nền tối + checkerboard qua pipeline cutout/fill, sửa ICC profile khi master grayscale xuất RGB `-bg.png`, kiểm `exif_transpose(mask)` + `manual_mask.is_file()` trong `_guard`, và test cực trị parallax không lộ bóng ma.
- **Bước tiếp:** hoàn thiện 3 bộ layer hero + checkerboard sheet + extremity check, rồi rà độc lập lượt 2.

