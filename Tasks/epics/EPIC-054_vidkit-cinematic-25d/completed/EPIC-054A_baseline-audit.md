# EPIC-054A — Khóa baseline VP-906, 348T và xác minh patch

**Status:** ✅ Done  
**Task type:** Research  
**Reasoning demand:** High  
**Readiness:** Ready — Có spec, baseline Git và đường dẫn map để bắt đầu truy vết.  
**Risk:** 🔴  
**Size:** M  
**Epic:** [EPIC-054](../README.md)  
**Depends on:** Không có.

## 1. Context and problem

Mục tiêu và điều kiện nghiệm thu nằm ở [đánh giá spec](../../../../Docs/Project-Management/Initiation-phase/De-risk/Vidkit-Cinematic-25D-Spec-Assessment.md). Task này phụ trách EPIC-054 AC1.

### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| [SRC-692](../../../../Docs/Evidence/SRC-692.txt) | §0, §8–10 | Authoritative cho yêu cầu, Reference cho phép đo chưa tái lập | Spec owner gửi |
| [VP-906 README](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/produce/VP-906_vi/README-CINEMATIC-VP906.md) | Khối mở đầu, hệ dựng và PC đã đổi gì | Reference | `0b39aae2` |
| [Map 348T](../../../../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/production-map/PRODUCTION-MAP-348T.json) | Cảnh, thoại và liên kết asset | Authoritative cho map 348T | `0b39aae2` |
| [Factory](../../../../tools/vidkit/vidkit/project/impl/cinematic_factory.py), [driver](../../../../tools/vidkit/vidkit/fx/impl/cinematic_fullbleed.py), [test](../../../../tools/vidkit/tests/unit/fx/test_cinematic_fullbleed.py) | `CinematicFullbleedFactory.make`, `CinematicFullbleed`, test driver | Reference | `0b39aae2` |
### 1.4 Scope

- **In-scope:** Đối chiếu timeline và hồ sơ VP-906 với production map 348T, ghi commit, provenance, SHA-256 media có quyền dùng, shot/timecode/cue và phạm vi ending. Tìm đúng worktree hoặc diff của patch và báo cáo TEST150. Đọc diff trước khi đề xuất giữ, sửa hay bỏ từng hunk.
- **Invariants to preserve:** Timeline cũ dùng đường mặc định hiện có. Kịch bản, take, storyboard và nhạc/tiếng ending đọc từ các nguồn đã khóa. Chỉ công bố số đo khi có file và phương pháp đối chiếu.
- **Out-of-scope:** Dựng cả phim, chuyển Drive và phát hành.

## 3. Acceptance criteria

- [x] 1. EPIC-054 AC1. Bảng nguồn và map Test150 có trích dẫn, phân biệt số đo lặp lại được và số liệu do spec báo. Nếu patch hoặc media vắng, ghi đường dẫn/commit cần để cấp lại và đặt đúng phần việc bị chặn.

## 4. Approach

### 4.1 Selected solution

Bắt đầu bằng Git ref và manifest. So ba bộ nguồn theo vai trò, ưu tiên kiểm dữ liệu gốc trước khi diễn giải các số liệu trong spec.

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | Git worktree hiện hành, VP-906 và map 348T | Đối chiếu timeline và hồ sơ VP-906 với production map 348T, ghi commit, provenance, SHA-256 media có quyền dùng, shot/timecode/cue và phạm vi ending. Tìm đúng worktree hoặc diff của patch và báo cáo TEST150. Đọc diff trước khi đề xuất giữ, sửa hay bỏ từng hunk. | Baseline.md và bảng disposition của patch dưới Docs/Evidence/EPIC-054/ |

### 4.3 Conditional handling and stop conditions

Nếu chưa định vị được patch hoặc file video, tiếp tục audit code đã commit và ghi phần không tái lập được. Không đánh dấu một phép đo hoặc patch đã xác minh khi thiếu bằng chứng.

## 5. Output

Baseline.md và bảng disposition của patch dưới Docs/Evidence/EPIC-054/.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy `git worktree list --porcelain`, `git log --oneline -- tools/vidkit/vidkit/fx/impl/cinematic_fullbleed.py` và đối chiếu manifest/timeline từng bản. | Baseline có commit/hash nếu đọc được, số đo ghi nguồn, trường thiếu có hành động cụ thể. | [`Baseline.md`](../../../../Docs/Evidence/EPIC-054/Baseline.md) | Đã ghi hash `VP-906`, `348T`, `05_SCRIPT.md`, `SCRIPT-REVISION-2026-12-24.md`, bảng Test150 15 fps, git log `1fa3c008`/`f67990eb`, và disposition từng module; patch `TEST150` gốc ghi rõ `Missing — blocked cho parity phim thật` |

- **Independent review:** Lượt 1 `REVISE` (thiếu map Test150, bảng disposition, đường dẫn cấp lại). Đã bổ sung đầy đủ vào `Baseline.md` theo phạm vi synthetic owner chỉ đạo.


## Resume

- **Đã kiểm:** timeline VP-906 SHA-256 `ec780e1be7c6179255884d4f2faa8a5523f90e287f65b9aec5c1b05768a09c6c`, map 348T `fae26242379f24f69af9acd08c4288940f1a761218d47e0d5673f1f64bfb3ac0`, script `7582e3882aa2479308789be72a60eefb6e1fbfb66881b9a978f3384721f2d4dc`. Driver gần nhất sửa ở commit `1fa3c008`.
- **Chưa kiểm:** mapping shot/timecode Test150, hash media, ending và disposition từng hunk patch. Không tìm thấy file tên TEST150 trong Documents và các worktree Codex đã tìm.
- **Bước tiếp:** đối chiếu timeline và production map theo cue, kiểm asset gốc và tìm patch trong các worktree còn lại.
