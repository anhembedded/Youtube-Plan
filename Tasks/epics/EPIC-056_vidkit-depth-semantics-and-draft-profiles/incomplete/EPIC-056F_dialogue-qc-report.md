# EPIC-056F — Nâng cấp `video-sound --stems --dialogue-qc` (`VK-AUD-01`)

**Status:** 🔵 Backlog  
**Task type:** Execution  
**Reasoning demand:** Medium  
**Readiness:** Blocked — Chờ [EPIC-056A](EPIC-056A_semantics-and-profile-design.md).  
**Risk:** 🟡  
**Size:** M  
**Epic:** [EPIC-056](../README.md)  
**Depends on:** [EPIC-056A](EPIC-056A_semantics-and-profile-design.md)

## 3. Acceptance criteria

- [ ] 1. `video-sound --stems --dialogue-qc` xuất JSON/CSV gồm LUFS theo cửa sổ thoại, mức BGM/SFX dưới thoại, chỉ số **phone-mono `300–3400 Hz`**, true peak/LRA, và danh sách **20 cửa sổ thoại tệ nhất** kèm cue ID/timestamp.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.project.test_video_sound tests.integration.test_audio_tools` | Xanh toàn bộ, có test xuất worst-20 JSON/CSV & dải 300–3400 Hz. | Not done | Not done |

- **Independent review:** Chờ rà độc lập khi có đầu ra.
