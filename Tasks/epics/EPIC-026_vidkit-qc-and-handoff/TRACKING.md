# EPIC-026 — Tracking

- **Epic:** [QC và bàn giao Vidkit](README.md)
- **Status:** 🔵 Planned · 0/6 Done.
- **Target completion:** Chưa ấn định, theo [Clarify C4](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md).

## 1. Schedule (Gantt)

Mỗi thanh một ngày quy ước để thể hiện thứ tự. Ngày bắt đầu sơ đồ là ngày lập kế hoạch. Thời lượng thực tế sẽ ghi khi từng task bắt đầu và kết thúc.

```mermaid
gantt
    title EPIC-026 - QC va ban giao Vidkit
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section Thiet ke
    EPIC-026A Hop dong             :a, 2026-11-29, 1d
    Chot dac ta                   :milestone, gd, after a, 0d
    section Ưu tiên 0
    EPIC-026B QC dung cau hinh     :b, after a, 1d
    EPIC-026C Trang thai ban giao :c, after b, 1d
    Kiem Ưu tiên 0                       :milestone, gp, after c, 0d
    section Ưu tiên 1
    EPIC-026D Giu ban tot          :d, after c, 1d
    Kiem Ưu tiên 1                       :milestone, gs, after d, 0d
    section Nghiem thu
    EPIC-026E Dau ra JSON          :e, after d, 1d
    EPIC-026F Phien moi doc lap   :f, after e, 1d
    Ket luan                      :milestone, endgate, after f, 0d
```

## 2. Task matrix

| Id | Kết quả | Nhánh | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-026A](incomplete/EPIC-026A_design-handoff-contract.md) | Khóa hợp đồng QC, trạng thái và bản dựng hiện hành | `main` | 🔴 | 🔵 Planned · Ready |
| [EPIC-026B](incomplete/EPIC-026B_shared-qc.md) | Ưu tiên 0 · Hai lệnh QC kiểm cùng ngách và phụ đề | `main` | 🔴 | 🔵 Planned · Blocked |
| [EPIC-026C](incomplete/EPIC-026C_handoff-state.md) | Ưu tiên 0 · Xác định đúng bước tiếp theo từ file thực tế | `main` | 🔴 | 🔵 Planned · Blocked |
| [EPIC-026D](incomplete/EPIC-026D_preserve-last-good-build.md) | Ưu tiên 1 · Bản tốt còn mở được sau khi dựng lỗi hoặc bị ngắt | `main` | 🔴 | 🔵 Planned · Blocked |
| [EPIC-026E](incomplete/EPIC-026E_machine-readable-next.md) | Trạng thái và lệnh tiếp theo đọc được bằng JSON | `main` | 🟡 | 🔵 Planned · Blocked |
| [EPIC-026F](incomplete/EPIC-026F_independent-agent-trial.md) | Kiểm hồi quy và bàn giao bằng một phiên AI mới | `main` | 🟡 | 🔵 Planned · Blocked |

## 3. Log

| Ngày | Mục | Kết quả |
| :--- | :--- | :--- |
| 2026-11-29 | Kế hoạch | Đã ghi mốc so sánh SRC-518 và sáu hợp đồng. A sẵn sàng thiết kế. |

## 4. Blockers and dependencies

A chốt hợp đồng. B cung cấp bằng chứng QC để C diễn giải. D dùng trạng thái C để khôi phục sau ngắt. E xuất trạng thái đã ổn định của C và D. F cần cả bốn kết quả B–E để thử tiếp quản độc lập.
