# EPIC-001 — Tracking (Tiến độ triển khai)

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress (Gate 3 De-risk)
- **Target completion:** Chưa có — chưa thiết lập deadline (Clarify C4, Q-008)
- **Renders:** Xem tốt trên GitHub Markdown, VS Code Mermaid preview hoặc mermaid.live.

---

## 1. Schedule (Gantt)

Thời lượng của C và D chưa được ước tính. Các thanh biểu đồ thể hiện thứ tự tuần tự và sẽ được cập nhật khi từng task được chia nhỏ.

```mermaid
gantt
    title EPIC-001 - Khoi dong du an, Gates 1 den 4
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Gate 1 Clarify
    EPIC-001A Clarify                     :done,      a, 2026-10-29, 2026-11-02
    Gate 1 approval                       :milestone, g1, 2026-11-02, 0d

    section Gate 2 Discover
    EPIC-001B1 Competitors & Genres       :done,      b1, 2026-11-02, 1d
    EPIC-001B2 System Thinking            :done,      b2, after b1, 1d
    EPIC-001B3 AI Tools Benchmark         :done,      b3, after b2, 1d
    EPIC-001B4 YouTube Policies           :done,      b4, after b3, 1d
    Gate 2 Discover approval              :milestone, g2, 2026-11-02, 0d

    section Gate 3 De-risk
    EPIC-001C1 Pilot Dossier & Fact Freeze:active,      c1, 2026-11-02, 1d
    EPIC-001C2 Script & Voiceover Spike   :active,      c2, after c1, 1d
    EPIC-001C3 3D Map & Visual Spike      :active,      c3, after c2, 1d
    EPIC-001C5 Pilot brief va doi chieu S-2:done,     c5, after c3, 1d
    EPIC-001C4 Assembly & Timebox Audit   :active,    c4, after c5, 1d
    EPIC-001C6 Chon nganh lan 2 (cancelled)     :done,    c6, 2026-11-03, 1d
    Gate 3 approval                       :milestone, g3, after c4, 0d

    section Gate 4 Plan
    EPIC-001D Plan (chua uoc tinh)        :           d, after g3, 1d
    Gate 4                                :milestone, g4, after d, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-001A](completed/EPIC-001A_clarify.md) | Clarify — Hiến chương dự án được phê duyệt | `claude/great-albattani-6cukhy` | 🟡 | 🟢 Done | 2026-11-02 |
| [EPIC-001B1](completed/EPIC-001B1_competitors-genres.md) | Discover — Nghiên cứu đối thủ & thể loại | `claude/great-albattani-6cukhy` | 🟡 | 🟢 Done | 2026-11-02 |
| [EPIC-001B2](completed/EPIC-001B2_system-thinking.md) | Discover — System Thinking: Toàn cảnh 2 chiến lược | `claude/great-albattani-6cukhy` | 🟡 | 🟢 Done | 2026-11-02 |
| [EPIC-001B3](completed/EPIC-001B3_ai-tools.md) | Discover — Benchmark công cụ AI & chi phí cho AMN-1 | `claude/great-albattani-6cukhy` | 🔴 | 🟢 Done | 2026-11-02 |
| [EPIC-001B4](completed/EPIC-001B4_youtube-policies.md) | Discover — Chính sách YouTube, Bản quyền & Nhãn AI | `claude/great-albattani-6cukhy` | 🔴 | 🟢 Done | 2026-11-02 |
| [EPIC-001C1](incomplete/EPIC-001C1_pilot-dossier-fact.md) | De-risk — Bảng dữ kiện có nguồn vụ Bạch Ngân (Spike S-1 v3) | `claude/great-albattani-6cukhy` | 🔴 | ⏹️ Tạm dừng (D-011: bỏ AMN-1) | — |
| [EPIC-001C2](incomplete/EPIC-001C2_pilot-script-voice.md) | De-risk — Kịch bản 3 hồi & Thuyết minh (Spike S-2) | `claude/great-albattani-6cukhy` | 🔴 | ⏹️ Tạm dừng (D-011: bỏ AMN-1) | — |
| [EPIC-001C3](incomplete/EPIC-001C3_pilot-map-visual.md) | De-risk — Sa bàn 3D & Visual AI (Spike S-3) | `claude/great-albattani-6cukhy` | 🔴 | ⏹️ Tạm dừng (D-011: bỏ AMN-1) | — |
| [EPIC-001C5](completed/EPIC-001C5_pilot-brief-and-script-audit.md) | De-risk — Pilot brief và đối chiếu kịch bản S-2 | `claude/great-albattani-6cukhy` | 🟠 | 🟢 Done | 2026-11-03 |
| [EPIC-001C4](incomplete/EPIC-001C4_pilot-assembly-timebox.md) | De-risk — Dựng phim, đo đạc C3 & audit YouTube (Spikes S-4, S-5) | `claude/great-albattani-6cukhy` | 🔴 | ⏹️ Tạm dừng (D-011: bỏ AMN-1) | — |
| [EPIC-001C6](cancelled/EPIC-001C6_rescore-niches-visual-cost.md) | Discover — Chọn ngách lần 2 (D-011) | `claude/great-albattani-6cukhy` | 🔴 | ❌ Cancelled (thay bằng EPIC-002) | — |
| EPIC-001D | Plan — Milestones & roadmap | — | 🟡 | 🔵 Planned | — |

---

## 3. Log

| Ngày | Hạng mục | Sự kiện và Kết quả |
| :--- | :--- | :--- |
| 2026-11-03 | EPIC-001C6 | Owner đề nghị quay lại chọn ngách vì không có toạ độ; ghi D-010, thêm CR-22 vào Discover, lập EPIC-001C6. |
| 2026-11-03 | EPIC-001C5 | Owner duyệt Pilot brief; lập Clip-Spec (chi tiết ba clip). Task hoàn thành. |
| 2026-11-03 | EPIC-001C5 | Owner chỉ ra chưa có quy trình làm video; lập EPIC-001C5 (pilot brief, đối chiếu S-2). Ghi D-007 (độ dài pilot 13–15 phút) và Q-015 (TRF-3). |
| 2026-11-02 | EPIC-001C1 | Owner duyệt vụ Bạch Ngân (D-005); lập S-1 v3, 37 dòng dữ kiện có nguồn; chờ owner đối chiếu bản gốc. |
| 2026-11-02 | EPIC-001C1 | Owner đổi vụ (D-004 thay D-003); đề xuất vụ Bạch Ngân 22/5/2021 có báo cáo chính thức, chờ Q-013. |
| 2026-11-02 | EPIC-001C1 | Đối chiếu nguồn: bảng S-1 mâu thuẫn với báo chí 2021 → S-1 Failed, A4 False; chờ Q-012. |
| 2026-11-02 | Rà soát Gate 3 | Mở lại EPIC-001C1..C3: chưa có vật chứng thật cho S-1..S-3; C3 = 14 giờ/tuần được owner xác nhận. |
| 2026-11-02 | EPIC-001C4 | Khởi động EPIC-001C4 (Spikes S-4, S-5): Hoàn tất blueprint kịch bản, prompt và thông số kỹ thuật; chuyển sang giai đoạn thực thi thu thập vật chứng cùng owner. |
| 2026-11-02 | EPIC-001C3 | Hoàn thành Spike S-3: Chuẩn hóa 3 presets 3D Earth, prompt visual AI điện ảnh và kiểm toán 100% tài nguyên sạch; task hoàn thành. |
| 2026-11-02 | EPIC-001C2 | Hoàn thành Spike S-2: Biên kịch 3 hồi 2.348 từ, kiểm toán từ vựng LEX-1..5 và thông số voiceover -14 LUFS; task hoàn thành. |
| 2026-11-02 | EPIC-001C1 | Hoàn thành Spike S-1: Khóa Bảng Fact Freeze Table sự vụ Ngao Thái Xuyên Việt 2021; task hoàn thành. |
| 2026-11-02 | Gate 2 | Gate 2 (Discover) được owner phê duyệt nghiệm thu; chính thức kích hoạt Gate 3 (De-risk Phase). |
| 2026-11-02 | EPIC-001B4 | Hoàn thành bộ quy chuẩn biên tập chuyển hóa 4 lớp, checklist bản quyền sạch 3 nguồn, ma trận nhãn AI và sổ tay từ khóa an toàn; task hoàn thành. Toàn bộ 4 task Discover (B1–B4) hoàn tất. |
| 2026-11-02 | EPIC-001B3 | Hoàn thành benchmark 25 giải pháp AI, giải quyết PRB-1..5 theo CR-1..5, dự toán ngân sách OPT-A ($22) vs OPT-B ($53) và 6 phác đồ TR-06..11; task hoàn thành. |
| 2026-10-29 | Scaffold | Khởi tạo Epic; bắt đầu EPIC-001A với Clarify v0.1. |
| 2026-10-29 | EPIC-001A | Hoàn thành 2 vòng câu hỏi; soạn Clarify v0.2. |
| 2026-10-30 | EPIC-001A | Clarify v0.3: bổ sung P3 và G7; thêm Assumption log và Source register vào Index. |
| 2026-10-30 | EPIC-001A | Clarify v0.4: kiểm tra 7 trang chính sách YouTube (SRC-3 đến SRC-9); mở Q-011 về hạng kiếm tiền. |
| 2026-11-02 | EPIC-001A | Chuyển đổi sang solo owner project (loại bỏ partner, sửa C7, đóng Q-010). Soạn Clarify v0.5. |
| 2026-11-02 | EPIC-001A | Gate 1 Charter được owner phê duyệt; task hoàn thành. |
| 2026-11-02 | EPIC-001B1 | Thu thập số liệu đối thủ thực tế và so sánh RPM vào Discover.md; task hoàn thành. |
| 2026-11-02 | Candidate Strategy | Thẩm định chiến lược Churn & Burn Douyin vs Remake Asset bằng chính sách AdSense (SRC-16, SRC-17) và dữ liệu thị trường MMO (SRC-18); cập nhật Clarify v1.2 và Discover v0.5. |
| 2026-11-02 | Localization | Bản ngữ hóa toàn bộ tài liệu dự án trong Docs và Tasks sang tiếng Việt kết hợp English terminology chuẩn hóa. |
| 2026-11-02 | EPIC-001B2 | Hoàn thành System Thinking với 4 trụ cột, 3 Mermaid diagrams, ghi nhận CS-001 và ban hành System-Thinking.md. |
| 2026-11-02 | EPIC-001B3 | Bắt đầu benchmark công cụ AI chuyên biệt cho ngách AMN-1; thiết lập incomplete/EPIC-001B3_ai-tools.md. |

---

## 4. Blockers and dependencies (Điểm nghẽn và Phụ thuộc)

| Yếu tố phụ thuộc | Tasks bị ảnh hưởng | Thẩm quyền xử lý | Trạng thái |
| :--- | :--- | :--- | :--- |
| Câu trả lời cho Q-001 đến Q-009 | EPIC-001A | The owner | ✅ Resolved: đã trả lời hoặc chuyển tiếp, 2026-10-29 |
| The owner phê duyệt Clarify §7 | EPIC-001A | The owner | ✅ Resolved: đã phê duyệt ngày 2026-11-02 |
| Owner chọn hướng cho pilot (Q-012) | EPIC-001C1, C2 | The owner | ✅ Resolved: đổi vụ (D-004), 2026-11-02 |
| Owner duyệt vụ Bạch Ngân làm pilot (Q-013) | EPIC-001C1..C4 | The owner | ✅ Resolved: D-005, 2026-11-02 |
| Owner mở bản gốc báo cáo (SRC-45) và xem video tham khảo | EPIC-001C1 | The owner | ⏹️ Owner miễn SRC-45 (2026-11-02); video tham khảo còn mở |
| Owner duyệt pilot brief | EPIC-001C5 | The owner | ✅ Resolved: duyệt 2026-11-03 |
| Owner dựng ba clip theo Clip-Spec; duyệt hay không dùng nhạc nền | EPIC-001C3, C4 | The owner | 🟡 Open |
