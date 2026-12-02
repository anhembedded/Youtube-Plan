# D-200 — Chốt phạm vi Discover mỏng cho AMN-15 (trả lời Q-047)

**Scope:** [AMN-15](../Niches/AMN-15_English-Learning-System/Niche.md), [EPIC-036](../../Tasks/epics/EPIC-036_discover-english-learning-system/README.md) (`EPIC-036A`)
**Date:** 2026-12-02
**Status:** Accepted
**Decided by:** The owner: *"ok, quyệt"* (chat, 2026-12-02, phê duyệt phương án đề xuất của [Q-047](../README.md#5-open-question-register)).
**Answers:** [Q-047](../README.md#5-open-question-register) (`G2`, `G3`, `Q-009` cho phạm vi khảo sát `AMN-15`)

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |
| ✅ Fact | đã kiểm tra từ nguồn có tên và ngày |

## 1. Context
[D-199](D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md) mở `AMN-15` vào Discover mỏng và mở [Q-047](../README.md#5-open-question-register) để chốt phạm vi trước khi chạy khảo sát thực địa `EPIC-036A`. Sau hai vòng rà soát, ứng viên series `SL-04` được cập nhật tại [Series-28-Day-Evaluation v0.2](../Niches/AMN-15_English-Learning-System/Research/Series-28-Day-Evaluation.md).

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| **A (Đã chọn).** Ưu tiên khảo sát `SL-04` (người lớn/SV học lại), giữ THPT SGK (`SL-01`) ở phạm vi phụ; Long-form chính (`4–6`/`8–10`/`12–15`p) + `Shorts` bổ trợ; AI song ngữ kèm *linguistic QA* bắt buộc | Giữ đúng *Core Value* (*Natural English*), không bỏ sớm phễu tìm kiếm SGK, không ép thời lượng theo mid-roll | Phải kiểm định chất lượng ngữ điệu AI và tải `C3` chia `4` ngách | Owner, 2026-12-02 (`Q-047`) |
| **B.** Chỉ khảo sát một nhánh (thuần THPT SGK hoặc thuần Shorts-first) | Phạm vi khảo sát hẹp hơn | Có nguy cơ bỏ sót khoảng trống tốt hơn ở phân khúc còn lại hoặc kẹt ngưỡng `20M` Shorts ([SRC-340](../README.md#7-source-register)) | [Discover AMN-15 §3](../Niches/AMN-15_English-Learning-System/Research/Discover.md#3-solution-landscape-góc-của-ngách) |

## 3. Decision
🟢 Phê duyệt phương án đề xuất của **[Q-047](../README.md#5-open-question-register)** để mở khóa [EPIC-036A](../../Tasks/epics/EPIC-036_discover-english-learning-system/incomplete/EPIC-036A_research-areas.md):
1. **Phân khúc khảo sát:** Ưu tiên **người lớn / sinh viên học lại (`SL-04`)** làm hướng chính; giữ **THPT bám SGK (`SL-01`)** làm hướng khảo sát phụ (không gộp hai đối tượng thành một nội dung).
2. **Trục định dạng:** **Long-form làm chính** (khảo sát `4–6`, `8–10`, `12–15` phút theo mục tiêu học tập, không khóa cứng thời lượng theo mid-roll) + **`Shorts` bổ trợ**.
3. **Giọng đọc:** **AI song ngữ (EN + VI)** với kiểm duyệt ngôn ngữ bắt buộc (*linguistic QA*).
4. **Ranh giới cổng:** Giữ `AMN-15` ở Discover mỏng (`4–6` giờ đề xuất, ưu tiên `Mức 0`); chưa lập kênh, chưa sản xuất video hay xây `Vocabulary Database` trước **Gate 2**.

## 4. Consequences
- Đóng [Q-047](../README.md#5-open-question-register) và mở khóa [EPIC-036A](../../Tasks/epics/EPIC-036_discover-english-learning-system/incomplete/EPIC-036A_research-areas.md) (`Ready` → thực thi `DA-1..DA-9`).
- Cập nhật `EPIC-036/README.md`, `EPIC-036/TRACKING.md`, `Docs/README.md` (§1a, §4, §5) và `Docs/Status.md`.
