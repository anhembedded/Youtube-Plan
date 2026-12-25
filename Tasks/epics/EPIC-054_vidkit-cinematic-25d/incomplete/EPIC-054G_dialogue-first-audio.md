# EPIC-054G — Mix ưu tiên thoại, stem và QC mono

**Status:** 🟡 In progress  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Blocked — Chờ kết quả phụ thuộc và khóa đầu vào trước khi giao thực thi.  
**Risk:** 🔴  
**Size:** L  
**Epic:** [EPIC-054](../README.md)  
**Depends on:** [EPIC-054B](EPIC-054B_design-contract.md)

## 1. Context and problem

Mục tiêu và điều kiện nghiệm thu nằm ở [đánh giá spec](../../../../Docs/Project-Management/Initiation-phase/De-risk/Vidkit-Cinematic-25D-Spec-Assessment.md). Task này phụ trách EPIC-054 AC4.

### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| [SRC-692](../../../../Docs/Evidence/SRC-692.txt) | §5, §8–9 | Authoritative cho yêu cầu, Reference cho phép đo chưa tái lập | Spec owner gửi |

### 1.4 Scope

- **In-scope:** Mở rộng tuyến ducking, video-sound và audio-only đang có. Đo trên cùng cửa sổ thoại, kiểm stem bus và xử lý đỉnh đầu ra, giữ timing và ending. Kiểm riêng fold-down, vùng sibilant và đoạn nghỉ chủ đích.
- **Invariants to preserve:** Timeline cũ dùng đường mặc định hiện có. Kịch bản, take, storyboard và nhạc/tiếng ending đọc từ các nguồn đã khóa. Chỉ công bố số đo khi có file và phương pháp đối chiếu.
- **Out-of-scope:** Dựng cả phim, chuyển Drive và phát hành.

## 3. Acceptance criteria

- [ ] 1. EPIC-054 AC4. Master có true peak ≤ −1 dBTP và gần −14 LUFS theo dung sai thiết kế. Có LRA, cửa sổ thoại/bus, QC mono/điện thoại và stem canh sample. Remux giữ luồng hình, cue epilogue và thời điểm bắt đầu/kết thúc.

## 4. Approach

### 4.1 Selected solution

Phương án dự kiến theo phạm vi trên. Khóa thiết kế, file/symbol, test command và nhánh xử lý ngoại lệ sau khi phụ thuộc hoàn tất.

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | Đầu ra task phụ thuộc và phần spec dẫn ở §1.3 | Mở rộng tuyến ducking, video-sound và audio-only đang có. Đo trên cùng cửa sổ thoại, kiểm stem bus và xử lý đỉnh đầu ra, giữ timing và ending. Kiểm riêng fold-down, vùng sibilant và đoạn nghỉ chủ đích. | Audio mixer, report, stems và bằng chứng audio-only |

### 4.3 Conditional handling and stop conditions

Khi thiếu nguồn chuẩn, tách phần phép thử synthetic có thể làm khỏi tiêu chí video thật còn mở. Báo lỗi thiết kế và cập nhật hợp đồng trước khi đổi cách triển khai.

## 5. Output

Audio mixer, report, stems và bằng chứng audio-only.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu tiêu chí §3 với bộ phép thử và file/hash đã chốt bởi nhiệm vụ upstream. | Có bằng chứng tái lập cho tiêu chí EPIC-054 AC4. | Not done | Not done |

- **Independent review:** Chờ rà độc lập khi có đầu ra.


## Resume

- **Đã làm:** sửa mixer dùng tất cả cue voice làm sidechain, đệm im lặng đến cuối video. Unit test đồ thị và mix FFmpeg thực tế hai cue voice với một cue BGM thành công.
- **Còn thiếu:** so sánh mức duck bằng cửa sổ thoại, các bus/stem và báo cáo intelligibility theo spec, rà độc lập và integration test đầy đủ.
- **Bước tiếp:** hoàn thiện test với nhiều cue và hai nền, kiểm tín hiệu sau câu cuối, rồi thực hiện các mục còn lại.
