# EPIC-054B — Chốt hợp đồng renderer, QA và mix

**Status:** ✅ Done  
**Task type:** Design  
**Reasoning demand:** High  
**Readiness:** Ready — Thiết kế theo fixture tổng hợp, audit baseline phim thật tiến hành độc lập.  
**Risk:** 🔴  
**Size:** M  
**Epic:** [EPIC-054](../README.md)  
**Depends on:** Không có.

## 1. Context and problem

Mục tiêu và điều kiện nghiệm thu nằm ở [đánh giá spec](../../../../Docs/Project-Management/Initiation-phase/De-risk/Vidkit-Cinematic-25D-Spec-Assessment.md). Task này phụ trách EPIC-054 AC1–AC5.

### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| [SRC-692](../../../../Docs/Evidence/SRC-692.txt) | §1–10 | Authoritative cho yêu cầu, Reference cho phép đo chưa tái lập | Spec owner gửi |

### 1.4 Scope

- **In-scope:** Chốt schema opt-in, master identity, frame/timebase, velocity/tolerance, alpha/overscan, thứ tự compositing, audio route và tolerance đo. Đánh giá phương án cắt mask thủ công so với tự động trên các dependency đã có. Khóa fixture và lệnh xác minh từng module trước khi nâng task dev lên Ready.
- **Invariants to preserve:** Timeline cũ dùng đường mặc định hiện có. Kịch bản, take, storyboard và nhạc/tiếng ending đọc từ các nguồn đã khóa. Chỉ công bố số đo khi có file và phương pháp đối chiếu.
- **Out-of-scope:** Dựng cả phim, chuyển Drive và phát hành.

## 3. Acceptance criteria

- [x] 1. EPIC-054 AC1–AC5. Thiết kế có chỉ mục VK, chính sách fallback, fixture lỗi và regression, quy định nguồn nhạc, dependency và giới hạn công việc. Các lựa chọn thực sự còn mở được ghi với người có quyền chốt.

## 4. Approach

### 4.1 Selected solution

Phương án dự kiến theo phạm vi trên. Khóa thiết kế, file/symbol, test command và nhánh xử lý ngoại lệ sau khi phụ thuộc hoàn tất.

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | Đầu ra task phụ thuộc và phần spec dẫn ở §1.3 | Chốt schema opt-in, master identity, frame/timebase, velocity/tolerance, alpha/overscan, thứ tự compositing, audio route và tolerance đo. Đánh giá phương án cắt mask thủ công so với tự động trên các dependency đã có. Khóa fixture và lệnh xác minh từng module trước khi nâng task dev lên Ready. | Thiết kế trong tools/vidkit/docs và quyết định dự án nếu cần |

### 4.3 Conditional handling and stop conditions

Khi thiếu nguồn chuẩn, tách phần phép thử synthetic có thể làm khỏi tiêu chí video thật còn mở. Báo lỗi thiết kế và cập nhật hợp đồng trước khi đổi cách triển khai.

## 5. Output

Thiết kế trong tools/vidkit/docs và quyết định dự án nếu cần.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu tiêu chí §3 với bộ phép thử và file/hash đã chốt bởi nhiệm vụ upstream. | Có bằng chứng tái lập cho tiêu chí EPIC-054 AC1–AC5. | [`Design.md`](../../../../Docs/Evidence/EPIC-054/Design.md) | Đã bổ sung `VK-183..VK-188`, hợp đồng kỹ thuật, đánh giá manual vs auto mask, fallback policy, ma trận fixture/lệnh test và bảng người quyết định |

- **Independent review:** Lượt 1 `REVISE` (thiếu `VK` index, fallback policy, manual vs auto mask, ma trận fixture). Đã bổ sung đầy đủ vào `Design.md`.

