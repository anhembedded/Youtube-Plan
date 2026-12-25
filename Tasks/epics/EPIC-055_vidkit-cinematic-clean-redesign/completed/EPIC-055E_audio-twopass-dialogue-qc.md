# EPIC-055E — Audio 2-pass linear `loudnorm`, sidechain `NichePack` và `DialogueQC`

**Status:** ✅ Done (2026-12-25)  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Ready — Contracts locked in EPIC-055A.
**Risk:** 🔴  
**Size:** M  
**Epic:** [EPIC-055](../README.md)  
**Depends on:** [EPIC-055A](EPIC-055A_redesign-contracts.md)

## 1. Context and problem

Chuyển `FfmpegSoundMixer` sang 2-pass linear `loudnorm` để stem cộng lại khớp master và không tăng âm nền đuôi im lặng; đưa thông số sidechain (`threshold`, `ratio`, `attack`, `release`) vào `NichePack`; tách `DialogueQC` (aggregate dialogue-gated LUFS, SFX-under-dialogue, mono fold-down) ra khỏi `StandardSoundCommand.run()` đang chạm trần 40/40 dòng.


### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| `Docs/Evidence/EPIC-055/Contracts.md` | §4 `AudioTwoPass` & `DialogueQC` | Authoritative | `dfe8ae94` |

### 1.4 Scope

- **In-scope:** Thực hiện đúng phạm vi đã khóa trong [Contracts.md](../../../../Docs/Evidence/EPIC-055/Contracts.md).
- **Invariants to preserve:** Giữ idkit.fx PURE, hàm <= 40 dòng, file <= 400 dòng, tương thích ngược VP-905/VP-906.
- **Out-of-scope:** Không GPU backend, không sửa media phim thật.

## 3. Acceptance criteria

- [ ] 1. Stem sau chuẩn hóa cộng khớp master (sai số đo được); true peak `≤ −1.0 dBTP` trên cả xung `0 dBFS`; `DialogueQC` xuất aggregate dialogue-gated LUFS + mono fold-down; `StandardSoundCommand.run()` dưới 40 dòng.

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Triển khai theo [Contracts.md](../../../../Docs/Evidence/EPIC-055/Contracts.md).
- **Rationale:** Đảm bảo seam mở rộng, dễ đổi hạ tầng, giảm chắp vá.
- **Decision / authority reference:** [Contracts.md](../../../../Docs/Evidence/EPIC-055/Contracts.md) (EPIC-055A).

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/vidkit/media/impl/ffmpeg_sound_mixer.py`, `tools/vidkit/vidkit/project/impl/dialogue_qc.py`, `video_sound_cli.py` | Áp contract và kiểm test | Xanh toàn bộ |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Lỗi vượt phạm vi chuyển sang follow-up ghi trong Pattern-Review.md.
- **Stop conditions:** Dừng nếu fail 	est_classes.py, 	est_dependencies.py hoặc hồi quy VP-906.

## 5. Output

`tools/vidkit/vidkit/media/impl/ffmpeg_sound_mixer.py`, `tools/vidkit/vidkit/project/impl/dialogue_qc.py`, `video_sound_cli.py`.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.unit.media.test_sound_mixer tests.module.project.test_video_sound tests.module.architecture.test_classes` | Xanh toàn bộ, có test regression cho `0 dBFS` impulse & mono fold-down. | Commit `HEAD` + [Pattern-Review.md](../../../../Docs/Evidence/EPIC-055/Pattern-Review.md) | PASS (69/69 test xanh) |

- **Independent review:** Chờ rà độc lập khi có đầu ra.
