# D-187 — Ba giá trị giao video của vidkit được miễn lớp trừu tượng

**Scope:** `tools/vidkit`, [TASK-021](../../Tasks/backlog/TASK-021_vidkit-mkv-subtitle-implementation.md)
**Date:** 2026-11-29
**Status:** Accepted
**Decided by:** The owner: *“Duyệt, rà lại luôn”*, trả lời Q-042 trong chat ngày 2026-11-29.
**Answers:** Q-042

## 1. Context

[D-072](D-072_vidkit-abstract-by-default-and-layout.md) yêu cầu owner duyệt mỗi lớp không có lớp trừu tượng. [D-186](D-186_vidkit-mkv-subtitle-delivery-design.md) cần ba giá trị chỉ chứa dữ liệu.

## 2. Options

| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| Duyệt ba giá trị | Truyền dữ liệu giữa các mô-đun bằng kiểu rõ tên | Danh sách miễn dài thêm | D-186 §3 |
| Không duyệt | Giữ danh sách | Phải thiết kế lại cách truyền dữ liệu | — |

## 3. Decision

🟢 Duyệt `core.SubtitleTrack`, `core.SubtitleStreamFacts`, `core.DeliveryPlan` trong `DATA_ALLOWLIST`, là giá trị bất biến không có hành vi. Duyệt này không bao gồm lớp nào khác.

## 4. Consequences

TASK-021 bước 2 thêm ba tên khi cài đặt. Không đổi chi phí, công cụ hay cổng duyệt. Câu hỏi Q-042 đóng.

## 5. Open questions

| ID | Question | Blocks | Asked on |
| :--- | :--- | :--- | :--- |
| — | Không có | — | — |
