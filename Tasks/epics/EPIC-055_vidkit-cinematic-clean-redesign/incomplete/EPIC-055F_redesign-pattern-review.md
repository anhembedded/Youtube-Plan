# EPIC-055F — Đánh giá lại toàn bộ code change & design pattern của epic

**Status:** 🔵 Backlog  
**Task type:** Review  
**Reasoning demand:** High  
**Readiness:** Blocked — Chờ [EPIC-055B](EPIC-055B_plate-cache-rgba-sampler.md), [EPIC-055C](EPIC-055C_unified-camera-state.md), [EPIC-055D](EPIC-055D_particle-pipeline-quarter-halation.md), [EPIC-055E](EPIC-055E_audio-twopass-dialogue-qc.md).  
**Risk:** 🟡  
**Size:** S  
**Epic:** [EPIC-055](../README.md)  
**Depends on:** [EPIC-055B](EPIC-055B_plate-cache-rgba-sampler.md), [EPIC-055C](EPIC-055C_unified-camera-state.md), [EPIC-055D](EPIC-055D_particle-pipeline-quarter-halation.md), [EPIC-055E](EPIC-055E_audio-twopass-dialogue-qc.md)

## 1. Context and problem

Task bắt buộc cuối mỗi epic (theo `.agents/skills/create-epic/SKILL.md` §6): rà soát độc lập **toàn bộ `git diff` của `EPIC-055`** để kiểm xem thay đổi có sạch, đúng trách nhiệm đơn lẻ hay còn dấu hiệu chắp vá cần áp dụng design pattern / redesign tiếp.

## 3. Acceptance criteria

- [ ] 1. Báo cáo độc lập rà toàn bộ code change của `EPIC-055` theo 4 trục: coupling & single source of truth, duplication/dead paths, design pattern fit (Strategy/Cache/Facade/Pipeline), và hàm/module chạm ngưỡng phức tạp. Mỗi phát hiện ghi rõ `Keep`, `Refactor ngay`, hoặc `Follow-up epic`.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Rà độc lập `git diff` từ baseline `EPIC-055A` tới `EPIC-055E` + kết quả `test_classes.py`. | Biên bản verdict rõ từng module, không bỏ sót nợ kỹ thuật. | Not done | Not done |

- **Independent review:** Bản thân task này là review độc lập cuối epic.
