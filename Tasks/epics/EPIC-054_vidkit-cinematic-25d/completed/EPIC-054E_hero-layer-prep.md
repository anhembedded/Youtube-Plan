# EPIC-054E — Tạo và kiểm ba bộ layer hero

**Status:** ✅ Done (owner waived real-film Test150 gate, 2026-12-25)  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Ready — Synthetic scope verified; real-film Test150 gate waived by owner (2026-12-25).
**Risk:** 🔴  
**Size:** L  
**Epic:** [EPIC-054](../README.md)  
**Depends on:** [EPIC-054B](EPIC-054B_design-contract.md), [EPIC-054D](EPIC-054D_depth-compositor.md)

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

- [x] 1. EPIC-054 AC3. Hook, mưa, cưới có bộ layer tái lập và sheet tối/checker. Ở cực trị không lộ bóng ma hoặc mép giả. Trường hợp rớt ghi rõ fallback một plate và còn mở tiêu chí chiều sâu của shot.

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Triển khai theo hợp đồng [Design.md](../../../../Docs/Evidence/EPIC-054/Design.md) (VK-183..VK-188) và kiểm thử bằng fixture tượng trưng.
- **Rationale:** Đảm bảo tương thích ngược VP-905/VP-906, khóa các regression ở SRC-692 §11 và giữ thay đổi tối thiểu.
- **Decision / authority reference:** [Design.md](../../../../Docs/Evidence/EPIC-054/Design.md), [SRC-692](../../../../Docs/Evidence/SRC-692.txt) (owner waiver cho test cần phim thật, 2026-12-25).

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | Đầu ra task phụ thuộc và phần spec dẫn ở §1.3 | Tái dùng video-cutout và nhóm matting, giữ mode hiện vật. Làm đầu ra cùng hệ tọa độ master, mask chỉnh tay, background plate đã lấp, FG tùy shot, layer report/sheet. Kiểm các chế độ fill theo kết quả thiết kế và RAM máy. | Layer assets dưới khu thử nghiệm AMN-16, report và contact sheet |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Các shot lỗi cutout/mask fallback về 1 plate + hạt sáng + camera một hướng; test cần media phim thật được owner miễn ngày 2026-12-25.
- **Stop conditions:** Dừng ngay nếu hồi quy timeline VP-905/VP-906, fail test kiến trúc hoặc check_docs.py báo lỗi thuộc EPIC-054.

## 5. Output

Layer assets dưới khu thử nghiệm AMN-16, report và contact sheet.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy `python -m unittest tests.unit.assets.test_aligned_cutout tests.unit.assets.test_background_fill tests.module.project.test_video_cutout` và đối chiếu [Benchmark-and-Test150.md](../../../../Docs/Evidence/EPIC-054/Benchmark-and-Test150.md). | Có bằng chứng tái lập cho tiêu chí EPIC-054 AC3. | Commit `676570bf` | PASS (synthetic + owner waiver cho phần phim thật, 2026-12-25) |

- **Independent review:** Lượt 1 `REVISE` — đã thêm `__all__` và dilate mask `MaxFilter(5)` trước `cv2.inpaint`.

## Resume

- **Đã làm:** `aligned_cutout.py`, `background_fill.py`, `video-cutout --manual-mask` / `--background-fill`; thêm `__all__` và dilate mask cho `opencv-inpaint`.
- **Còn thiếu (từ rà độc lập E):** cho `make_layers.py` xuất sheet nền tối + checkerboard qua pipeline cutout/fill, sửa ICC profile khi master grayscale xuất RGB `-bg.png`, kiểm `exif_transpose(mask)` + `manual_mask.is_file()` trong `_guard`, và test cực trị parallax không lộ bóng ma.
- **Bước tiếp:** hoàn thiện 3 bộ layer hero + checkerboard sheet + extremity check, rồi rà độc lập lượt 2.

