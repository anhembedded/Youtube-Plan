# TASK-034 — Rà giọng Nathan và phép đảo hệ quy chiếu

**Status:** ✅ Done (2026-12-19)
**Task type:** Design
**Reasoning demand:** Medium — kiểm ngữ cảnh dùng meme và chọn thủ pháp phù hợp lập luận.
**Readiness:** Ready — owner định rõ giọng, nhịp, yêu cầu tìm nguồn và cách lật góc nhìn.
**Priority:** P2
**Board:** Ban hành rule v1.1, khảo sát câu nói mạng và cập nhật brief BN-01 v0.3.
**Source:** Owner, [SRC-676](../../Docs/Niches/AMN-17_Boc-Nghia/Sources.md), 2026-12-19.
**Risk:** 🟢 — tài liệu biên tập.
**Size:** S — một lượt khảo sát và đồng bộ tài liệu.
**Depends on:** [D-239](../../Docs/Decisions/D-239_amn17-gate2-bn01-narrow.md), [D-241](../../Docs/Decisions/D-241_amn17-channel-name-and-layer0.md).

## 1. Context and problem

Owner chốt mức châm biếm và khiêu khích cần có, yêu cầu đi thẳng vào nghịch lý và khảo sát cách giới trẻ tung miếng.

### 1.3 Required inputs

| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [D-242](../../Docs/Decisions/D-242_amn17-editorial-voice-and-moral-frame.md) | Phạm vi sửa giọng và nguồn owner | Authoritative | 2026-12-19 |
| [D-239](../../Docs/Decisions/D-239_amn17-gate2-bn01-narrow.md) | § Phạm vi và căn cứ | Authoritative | Gate 2 |
| [Nguồn AMN-17](../../Docs/Niches/AMN-17_Boc-Nghia/Sources.md) | SRC-677 đến SRC-680 | Reference | Đọc 2026-12-19 |

### 1.4 Scope

- **In-scope:** Quy chuẩn biên tập, Charter, khảo sát ngôn ngữ mạng và brief BN-01.
- **Out-of-scope:** Sản xuất hình, thoại hay video.
- **Invariants to preserve:** Khung bằng chứng, phản chứng và trạng thái QG-1 của BN-01.

## 3. Acceptance criteria

- [x] 1. Rule nêu giọng Nathan, nhịp mở và đóng từng phần, cùng phép đảo rồi chấm lại.
- [x] 2. Có ví dụ viết riêng kèm nguồn gốc thủ pháp, brief cập nhật có phản chứng và QG-1 giữ điều kiện (PB-1, PB-2, PB-5).

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Dùng thủ pháp câu đùa và các cụm từ hợp ngữ cảnh, giữ ví dụ tham khảo ngoài lời dẫn chính thức.
- **Rationale:** Bản sắc của Nathan đến từ chỗ bẻ góc và điều được đem ra mỉa.
- **Decision / authority reference:** [D-242](../../Docs/Decisions/D-242_amn17-editorial-voice-and-moral-frame.md).

### 4.2 Execution plan

| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Research và Sources | Đối chiếu cách dùng và viết câu mẫu | Có bốn nguồn, sáu cách tung miếng |
| 2 | CH-1, rules/01 và BN-01 | Áp dụng nguyên tắc giọng và phép đảo | Quy chuẩn v1.1, brief v0.3 |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Dùng ví dụ giả định ở nơi còn thiếu căn cứ về động cơ.
- **Stop conditions:** Dừng ở tài liệu theo phạm vi được giao.

## 5. Output

- [Ghi chú khảo sát](../../Docs/Niches/AMN-17_Boc-Nghia/Research/Gen-Z-Humor-2026-12.md).
- [Quy chuẩn biên tập](../../Docs/Niches/AMN-17_Boc-Nghia/rules/01_EDITORIAL_RULES.md).
- [Brief BN-01](../../Docs/Niches/AMN-17_Boc-Nghia/Videos/bn01-hai-thuoc-do-2026/01_EDITORIAL_DIRECTION.md).

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `Đối chiếu ED-PRIN-01 đến 06 với SRC-676` | Có đủ giọng, nhịp và phép đảo | rule v1.1 | Pass |
| 2 | `python .github/scripts/check_docs.py` và đọc brief §4/§5b/§7 | Có nguồn, phản chứng và cổng thống nhất | brief v0.3, Tracking | Pass |

- **Independent review:** Rà biên tập cấp tài liệu. Trạng thái kiểm độc lập của tập ghi ở Tracking.

## Notes

Theo SRC-681, rule v1.2 và brief v0.4 ghi rõ mẫu câu, meme và thủ pháp là tham khảo. Mỗi tập được chọn cách kể và viết miếng mới theo chủ đề.
