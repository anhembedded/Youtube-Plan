# EPIC-054I — Dựng Test150 và đóng gói bằng chứng

**Status:** 🔵 Backlog  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Blocked — Chờ kết quả phụ thuộc và khóa đầu vào trước khi giao thực thi.  
**Risk:** 🔴  
**Size:** M  
**Epic:** [EPIC-054](../README.md)  
**Depends on:** [EPIC-054C](EPIC-054C_camera-continuity.md), [EPIC-054D](EPIC-054D_depth-compositor.md), [EPIC-054E](EPIC-054E_hero-layer-prep.md), [EPIC-054F](EPIC-054F_practical-light-particles.md), [EPIC-054G](EPIC-054G_dialogue-first-audio.md), [EPIC-054H](EPIC-054H_render-profile.md)

## 1. Context and problem

Mục tiêu và điều kiện nghiệm thu nằm ở [đánh giá spec](../../../../Docs/Project-Management/Initiation-phase/De-risk/Vidkit-Cinematic-25D-Spec-Assessment.md). Task này phụ trách EPIC-054 AC1–AC5.

### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| [SRC-692](../../../../Docs/Evidence/SRC-692.txt) | §8–10 | Authoritative cho yêu cầu, Reference cho phép đo chưa tái lập | Spec owner gửi |

### 1.4 Scope

- **In-scope:** Tạo timeline thử từ map đã khóa và asset đã xác minh. Chạy lint, render, kiểm độ dài/mux, lấy frame quanh biên và ghép gói QC. So VP-905/906 trên timeline có thể tái lập, ghi mismatch nguồn hoặc toolchain.
- **Invariants to preserve:** Timeline cũ dùng đường mặc định hiện có. Kịch bản, take, storyboard và nhạc/tiếng ending đọc từ các nguồn đã khóa. Chỉ công bố số đo khi có file và phương pháp đối chiếu.
- **Out-of-scope:** Dựng cả phim, chuyển Drive và phát hành.

## 3. Acceptance criteria

- [ ] 1. EPIC-054 AC1–AC5. Có 4 đoạn tổng 150,1 giây theo mốc biên đã lượng tử hóa, ba so sánh hero, một đối chiếu ending, báo cáo camera/audio/benchmark và liên kết file có hash. Fallback có nhãn; mục tiêu chưa đạt được nêu rõ.

## 4. Approach

### 4.1 Selected solution

Phương án dự kiến theo phạm vi trên. Khóa thiết kế, file/symbol, test command và nhánh xử lý ngoại lệ sau khi phụ thuộc hoàn tất.

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | Đầu ra task phụ thuộc và phần spec dẫn ở §1.3 | Tạo timeline thử từ map đã khóa và asset đã xác minh. Chạy lint, render, kiểm độ dài/mux, lấy frame quanh biên và ghép gói QC. So VP-905/906 trên timeline có thể tái lập, ghi mismatch nguồn hoặc toolchain. | Test150, manifest, lệnh dựng, QC log và bundle duyệt |

### 4.3 Conditional handling and stop conditions

Khi thiếu nguồn chuẩn, tách phần phép thử synthetic có thể làm khỏi tiêu chí video thật còn mở. Báo lỗi thiết kế và cập nhật hợp đồng trước khi đổi cách triển khai.

## 5. Output

Test150, manifest, lệnh dựng, QC log và bundle duyệt.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu tiêu chí §3 với bộ phép thử và file/hash đã chốt bởi nhiệm vụ upstream. | Có bằng chứng tái lập cho tiêu chí EPIC-054 AC1–AC5. | Not done | Not done |

- **Independent review:** Chờ rà độc lập khi có đầu ra.

