# EPIC-055E — Audio 2-pass linear `loudnorm`, sidechain `NichePack` và `DialogueQC`

**Status:** 🔵 Backlog  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Blocked — Chờ [EPIC-055A](../completed/EPIC-055A_redesign-contracts.md).  
**Risk:** 🔴  
**Size:** M  
**Epic:** [EPIC-055](../README.md)  
**Depends on:** [EPIC-055A](../completed/EPIC-055A_redesign-contracts.md)

## 1. Context and problem

Chuyển `FfmpegSoundMixer` sang 2-pass linear `loudnorm` để stem cộng lại khớp master và không tăng âm nền đuôi im lặng; đưa thông số sidechain (`threshold`, `ratio`, `attack`, `release`) vào `NichePack`; tách `DialogueQC` (aggregate dialogue-gated LUFS, SFX-under-dialogue, mono fold-down) ra khỏi `StandardSoundCommand.run()` đang chạm trần 40/40 dòng.

## 3. Acceptance criteria

- [ ] 1. Stem sau chuẩn hóa cộng khớp master (sai số đo được); true peak `≤ −1.0 dBTP` trên cả xung `0 dBFS`; `DialogueQC` xuất aggregate dialogue-gated LUFS + mono fold-down; `StandardSoundCommand.run()` dưới 40 dòng.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy `test_sound_mixer`, `test_video_sound`, `test_audio_tools` và `test_classes.py`. | Xanh toàn bộ, có test regression cho `0 dBFS` impulse & mono fold-down. | Not done | Not done |

- **Independent review:** Chờ rà độc lập khi có đầu ra.
