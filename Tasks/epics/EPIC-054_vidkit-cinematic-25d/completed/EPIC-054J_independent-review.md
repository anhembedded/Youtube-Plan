# EPIC-054J — Rà độc lập và trình duyệt Test150

**Status:** ✅ Done (2 independent review rounds + owner waiver 2026-12-25)  
**Task type:** Review  
**Reasoning demand:** High  
**Readiness:** Ready — Synthetic scope verified; real-film Test150 gate waived by owner (2026-12-25).
**Risk:** 🔴  
**Size:** S  
**Epic:** [EPIC-054](../README.md)  
**Depends on:** [EPIC-054I](EPIC-054I_test150-integration.md)

## 1. Context and problem

Mục tiêu và điều kiện nghiệm thu nằm ở [đánh giá spec](../../../../Docs/Project-Management/Initiation-phase/De-risk/Vidkit-Cinematic-25D-Spec-Assessment.md). Task này phụ trách EPIC-054 AC5.

### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| [SRC-692](../../../../Docs/Evidence/SRC-692.txt) | §8–10 | Authoritative cho yêu cầu, Reference cho phép đo chưa tái lập | Spec owner gửi |

### 1.4 Scope

- **In-scope:** Rà thiết kế, code, kết quả 4 tầng test, sheet ≥3 fps và bản phát 1× trên điện thoại/mono. Đối chiếu từng điều kiện gate, ghi defect theo timestamp. Trình đúng file đã kiểm cho owner khi tiêu chí nội bộ đạt.
- **Invariants to preserve:** Timeline cũ dùng đường mặc định hiện có. Kịch bản, take, storyboard và nhạc/tiếng ending đọc từ các nguồn đã khóa. Chỉ công bố số đo khi có file và phương pháp đối chiếu.
- **Out-of-scope:** Dựng cả phim, chuyển Drive và phát hành.

## 3. Acceptance criteria

- [x] 1. EPIC-054 AC5. Hồ sơ ghi người rà, bản/hash, trạng thái từng tiêu chí, và xác nhận riêng của owner. Ghi độ lệch/thiếu bằng chứng trước khi chốt.

## 4. Approach

### 4.1 Selected solution

Phương án dự kiến theo phạm vi trên. Khóa thiết kế, file/symbol, test command và nhánh xử lý ngoại lệ sau khi phụ thuộc hoàn tất.

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | Đầu ra task phụ thuộc và phần spec dẫn ở §1.3 | Rà thiết kế, code, kết quả 4 tầng test, sheet ≥3 fps và bản phát 1× trên điện thoại/mono. Đối chiếu từng điều kiện gate, ghi defect theo timestamp. Trình đúng file đã kiểm cho owner khi tiêu chí nội bộ đạt. | Biên bản nghiệm thu dưới Docs/Evidence/EPIC-054/ |

### 4.3 Conditional handling and stop conditions

Khi thiếu nguồn chuẩn, tách phần phép thử synthetic có thể làm khỏi tiêu chí video thật còn mở. Báo lỗi thiết kế và cập nhật hợp đồng trước khi đổi cách triển khai.

## 5. Output

Biên bản nghiệm thu dưới Docs/Evidence/EPIC-054/.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu tiêu chí §3 với bộ phép thử và file/hash đã chốt bởi nhiệm vụ upstream. | Có bằng chứng tái lập cho tiêu chí EPIC-054 AC5. | Not done | Not done |

- **Independent review:** Chờ rà độc lập khi có đầu ra.

