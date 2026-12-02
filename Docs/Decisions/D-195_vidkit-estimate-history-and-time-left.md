# D-195 — `vidkit`: bỏ ước lượng bằng khung vẽ thử; trước khi dựng chỉ ước từ lịch sử, trong lúc dựng in thời gian còn lại

**Scope:** [TASK-024](../../Tasks/backlog/TASK-024_vidkit-robustness-and-sample-estimate.md); thay phần `sample` của [D-191](D-191_vidkit-fast-inspection.md) §3.7 (D-191 không sửa)
**Date:** 2026-12-02
**Status:** Accepted
**Decided by:** Owner trong chat, 2026-12-02: *"chọn b đi, làm luôn"* (chọn phương án (b) trợ lý đưa ra ở Notes của TASK-024: thay ước lượng `sample` bằng thời gian còn lại tính trong lúc dựng).
**Answers:** tiêu chí 4 của TASK-024 (đích CR-3 không đạt trên `VP-021_en`)

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã xác nhận từ nguồn có tên, kèm ngày kiểm |
| 🟢 Owner decision | owner quyết, trích một lần rồi dịch |

## 1. Context
✅ D-191 §3.7 ước lượng khi chưa có lịch sử bằng cách vẽ 3 khung trong tiến trình cha (`sample`). Số đo trên máy này, 2026-12-01 và 2026-12-02 (Notes của EPIC-034I và TASK-024): lệch +54% đến +743% lúc đầu; thêm khung khởi động còn -33% đến +84% (+258% lần đầu khi đĩa lạnh); 15 khung hay cụm khung liền nhau tốt cho dự án này lại tệ cho dự án kia. Vẽ vài khung lẻ không phản ánh lần dựng thật (bộ đệm theo cụm của tiến trình vẽ, mã hóa, khởi động, trộn âm). `history` lệch -3,9% đến +8,9%.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| a. Giữ `sample`, ghi là ước lượng thô | Có một con số trước lần dựng đầu | Sai đến vài lần; dễ chọn sai mức chất lượng |
| b. Bỏ `sample`; trong lúc dựng in thời gian còn lại (chọn) | Con số dựa trên tốc độ đo thật của chính lần dựng | Lần dựng đầu của một mức chất lượng không có con số trước khi bắt đầu |

## 3. Decision
🟢 Phương án b. Trước khi dựng: chỉ `history` (lần dựng gần nhất cùng mức chất lượng, bộ mã hóa, cỡ khung); không có thì `method` là `none`, `seconds` là `null`, dòng in `estimate: none yet`. Trong lúc vẽ: từ 5% số khung, mỗi dòng tiến độ thêm `about N s left`. Không vẽ khung nào trong tiến trình cha để ước lượng. 5% là con số của công cụ (trước đó tốc độ còn mang thời gian khởi động), không phải của kênh.

## 4. Consequences
`RunEstimator.estimate` bỏ `ctx`, `renderer`, `measured`; khóa JSON `estimate` giữ ba trường, giá trị mới `none`. USAGE, SPEC `VK-112`, `CONTRACTS.md`, `modules/project.md`, `modules/render.md`, Vocabulary, `use-vidkit` sửa cùng commit. Thời gian còn lại chỉ tính phần vẽ và mã hóa, chưa gồm kiểm tệp sau đó (vài phần mười giây đến vài giây).

## 5. Open questions
Không có.
