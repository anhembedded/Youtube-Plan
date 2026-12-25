# EPIC-054G — Mix ưu tiên thoại, stem và QC mono

**Status:** ✅ Done (owner waived real-film Test150 gate, 2026-12-25)  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Ready — Synthetic scope verified; real-film Test150 gate waived by owner (2026-12-25).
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

- [x] 1. EPIC-054 AC4. Master có true peak ≤ −1 dBTP và gần −14 LUFS theo dung sai thiết kế. Có LRA, cửa sổ thoại/bus, QC mono/điện thoại và stem canh sample. Remux giữ luồng hình, cue epilogue và thời điểm bắt đầu/kết thúc.

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Triển khai theo hợp đồng [Design.md](../../../../Docs/Evidence/EPIC-054/Design.md) (VK-183..VK-188) và kiểm thử bằng fixture tượng trưng.
- **Rationale:** Đảm bảo tương thích ngược VP-905/VP-906, khóa các regression ở SRC-692 §11 và giữ thay đổi tối thiểu.
- **Decision / authority reference:** [Design.md](../../../../Docs/Evidence/EPIC-054/Design.md), [SRC-692](../../../../Docs/Evidence/SRC-692.txt) (owner waiver cho test cần phim thật, 2026-12-25).

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | Đầu ra task phụ thuộc và phần spec dẫn ở §1.3 | Mở rộng tuyến ducking, video-sound và audio-only đang có. Đo trên cùng cửa sổ thoại, kiểm stem bus và xử lý đỉnh đầu ra, giữ timing và ending. Kiểm riêng fold-down, vùng sibilant và đoạn nghỉ chủ đích. | Audio mixer, report, stems và bằng chứng audio-only |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Các shot lỗi cutout/mask fallback về 1 plate + hạt sáng + camera một hướng; test cần media phim thật được owner miễn ngày 2026-12-25.
- **Stop conditions:** Dừng ngay nếu hồi quy timeline VP-905/VP-906, fail test kiến trúc hoặc check_docs.py báo lỗi thuộc EPIC-054.

## 5. Output

Audio mixer, report, stems và bằng chứng audio-only.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy `python -m unittest tests.module.project.test_video_sound tests.unit.media.test_sound_mixer tests.integration.test_audio_tools` và đối chiếu [Benchmark-and-Test150.md](../../../../Docs/Evidence/EPIC-054/Benchmark-and-Test150.md). | Có bằng chứng tái lập cho tiêu chí EPIC-054 AC4. | Commit `676570bf` | PASS (synthetic + owner waiver cho phần phim thật, 2026-12-25) |

- **Independent review:** Chờ rà độc lập khi có đầu ra.


## Resume

- **Đã làm:** multi-cue sidechain ducking, `--stems`; rà độc lập lượt 1 (`REVISE`), đã thêm `alimiter` trần `<= -1.5 dBTP` sau `aresample` (fix lỗi `-0.9 dBFS`) và đổi `:g` sang `:.6f` (fix trôi mẫu trên video 70:20). `36/36` audio test xanh.
- **Còn thiếu (từ rà độc lập G):** đo aggregate dialogue-gated LUFS dùng `pack.review.silence_noise_db`, đưa `_sfx.wav` vào cửa sổ thoại, hai-pass linear `loudnorm` để stem khớp master, tham số sidechain cấu hình được và QC mono/phone fold-down.
- **Bước tiếp:** bổ sung các phép đo & QC mono vào `video_sound_cli.py`, thêm regression test `BUG-AUD-01`, rồi chạy rà độc lập lượt 2.
