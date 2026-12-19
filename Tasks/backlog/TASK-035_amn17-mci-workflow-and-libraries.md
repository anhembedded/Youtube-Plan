# TASK-035 — Đưa MCI vào quy trình AMN-17

**Status:** ✅ Done (2026-12-19)
**Task type:** Design
**Reasoning demand:** Medium — chuyển review thành quy trình áp dụng được mà vẫn giữ quyền chọn theo tập.
**Readiness:** Ready — owner giao cập nhật review và đã xác định nguyên tắc dùng tham khảo.
**Priority:** P2
**Board:** Đưa MCI và hai kho chất liệu vào quy trình AMN-17.
**Source:** Owner, [SRC-682](../../Docs/Niches/AMN-17_Boc-Nghia/Sources.md).
**Risk:** 🟢 — hồ sơ nghiên cứu và quy trình biên tập.
**Size:** S — một quy trình và hai kho khởi tạo.
**Depends on:** [D-242](../../Docs/Decisions/D-242_amn17-editorial-voice-and-moral-frame.md).

## 1. Context and problem

Review của owner mở rộng việc tham khảo meme thành nghiên cứu văn hóa Internet, ngôn ngữ đời sống và cơ chế hài.

### 1.3 Required inputs

| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [D-243](../../Docs/Decisions/D-243_amn17-mci-workflow.md) | Phạm vi của yêu cầu owner | Authoritative | SRC-681, SRC-682 |
| [Quy chuẩn biên tập](../../Docs/Niches/AMN-17_Boc-Nghia/rules/01_EDITORIAL_RULES.md) | ED-PRIN-04, ED-PRIN-05 | Authoritative | v1.2 |
| [Khảo sát tháng 12](../../Docs/Niches/AMN-17_Boc-Nghia/Research/Gen-Z-Humor-2026-12.md) | Sáu mẫu và căn cứ nguồn | Reference | 2026-12-19 |

### 1.4 Scope

- **In-scope:** Quy trình MCI, hai kho tham khảo và liên kết từ quy chuẩn kênh.
- **Out-of-scope:** Sản xuất nội dung, thu thập dữ liệu mới hoặc tạo hồ sơ sản xuất cho BN-01.
- **Invariants to preserve:** Chủ đề quyết định cách kể. Từng tập được bỏ toàn bộ mẫu và vẫn theo cổng hiện hành.

## 3. Acceptance criteria

- [x] 1. Có đủ sáu bước, ba loại chất liệu, chính sách nguồn và cách rà tự nhiên.
- [x] 2. Có hai kho riêng, sáu thẻ đầu tiên ghi đúng giới hạn nguồn và đường dẫn từ chỉ mục kênh.

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Tích hợp MCI trong Workflow và đặt các kho trong Research.
- **Rationale:** Các nhận định quan sát và chất liệu theo thời điểm cần cập nhật được độc lập với quy chuẩn.
- **Decision / authority reference:** [D-243](../../Docs/Decisions/D-243_amn17-mci-workflow.md).

### 4.2 Execution plan

| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Workflow/MCI.md | Tổng hợp sáu bước, loại chất liệu và tiêu chí review | Quy trình sử dụng được khi có nhu cầu |
| 2 | Research/MCI | Chuyển sáu ghi chú cũ và liệt kê cơ chế | Hai kho tách độc lập |
| 3 | Channel/README.md và rules/01 | Dẫn quy trình vào chỉ mục và quy chuẩn | Tìm được MCI từ hồ sơ kênh |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Nguồn thứ cấp được ghi đúng phạm vi quan sát, trạng thái chưa rõ để Unknown.
- **Stop conditions:** Dừng ở tài liệu khi việc tiếp theo cần truy cập riêng tư hoặc chuyển sang sản xuất.

## 5. Output

- [Quy trình MCI](../../Docs/Niches/AMN-17_Boc-Nghia/Workflow/MCI.md).
- [Kho ngắn hạn](../../Docs/Niches/AMN-17_Boc-Nghia/Research/MCI/Meme-and-Language-Archive.md) và [kho cơ chế](../../Docs/Niches/AMN-17_Boc-Nghia/Research/MCI/Humor-Mechanics-Library.md).

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `Đối chiếu MCI-01 đến MCI-06 và MG-01 đến MG-07` | Đủ bước và tiêu chí, không có chỉ tiêu meme | Workflow/MCI.md | Pass |
| 2 | `python .github/scripts/check_docs.py` và so sáu thẻ với khảo sát | Có liên kết và đúng loại bằng chứng | CH-6 và hai kho | Pass |

- **Independent review:** Việc cập nhật tài liệu theo review owner. Không có cổng nghiệm thu video trong phạm vi.
