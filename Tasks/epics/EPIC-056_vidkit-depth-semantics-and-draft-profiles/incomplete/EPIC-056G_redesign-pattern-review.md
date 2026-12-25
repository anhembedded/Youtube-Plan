# EPIC-056G — Đánh giá lại toàn bộ code change & design pattern của epic

**Status:** 🔵 Backlog  
**Task type:** Review  
**Reasoning demand:** High  
**Readiness:** Blocked — Chờ [EPIC-056B](EPIC-056B_depth-clock-anchor-coverage-roles.md), [EPIC-056C](EPIC-056C_docs-schema-blur-units.md), [EPIC-056D](EPIC-056D_prescaled-plate-cache-and-profiles.md), [EPIC-056E](EPIC-056E_video-depth-prep-command.md), [EPIC-056F](EPIC-056F_dialogue-qc-report.md).  
**Risk:** 🟡  
**Size:** S  
**Epic:** [EPIC-056](../README.md)  
**Depends on:** [EPIC-056B](EPIC-056B_depth-clock-anchor-coverage-roles.md), [EPIC-056C](EPIC-056C_docs-schema-blur-units.md), [EPIC-056D](EPIC-056D_prescaled-plate-cache-and-profiles.md), [EPIC-056E](EPIC-056E_video-depth-prep-command.md), [EPIC-056F](EPIC-056F_dialogue-qc-report.md)

## 1. Context and problem

Task bắt buộc cuối mỗi epic (theo `.agents/skills/create-epic/SKILL.md` §6): rà soát độc lập **toàn bộ `git diff` của `EPIC-056`** xem có cần redesign hay áp dụng design pattern nào không (thay vì chắp vá), và kiểm tính dễ mở rộng/đổi hạ tầng.

## 3. Acceptance criteria

- [ ] 1. Báo cáo độc lập rà toàn bộ code change của `EPIC-056` theo 4 trục: coupling & extensibility seams, duplication/dead paths, design pattern fit, và ngưỡng kích thước hàm/file (`test_classes.py`). Mỗi module có verdict `Keep` / `Refactor` / `Follow-up epic`.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Rà độc lập `git diff` của `EPIC-056` + `tests.module.architecture.*`. | Biên bản verdict rõ từng module. | Not done | Not done |

- **Independent review:** Bản thân task này là review độc lập cuối epic.
