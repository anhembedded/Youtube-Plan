# De-risk — EPIC-035 module ý định của `vidkit`

| Field | Value |
| :--- | :--- |
| Version | 0.1 (Complete) |
| Status | S-1 đã chạy (2026-12-02) |
| Inputs | [README EPIC-035](../../../../../Tasks/epics/EPIC-035_vidkit-ai-first-engine/README.md) |
| Next step | EPIC-035A thiết kế module `intent` từ kết quả S-1 |

**Revision history**

| Version | Date | Description |
| :--- | :--- | :--- |
| 0.1 | 2026-12-02 | S-1: viết lại `VP-021_en` SC-3 bằng ý định |

---

## Summary
| ID | Question (short) | Verdict | Effect | File |
| :--- | :--- | :--- | :--- | :--- |
| S-1 | Ý định có dựng ra đúng một cảnh thật và ngắn hơn không | Confirmed (một cảnh) | Giữ hướng module `intent`; thêm sổ nguồn, bảng địa danh, hộp chủ thể theo ảnh vào thiết kế | [S-1](S1_intent-rewrite-sc3.md) |

## Changes this evidence asks for
1. EPIC-035A: thiết kế ba tầng dữ liệu (gói ngách, sổ của video, cảnh) theo S-1.
2. EPIC-035B: `video-frame --compare` dùng được với `--scenes`.
