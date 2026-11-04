# EPIC-001 — Khởi động dự án: Gates 1 đến 4

- **Status:** ⏸️ Cập nhật 2026-11-04: Gate 1 duyệt lại theo Clarify 2.x (D-012); Gate 2 và 3 nay tính theo từng ngách (Approach §5); De-risk của AMN-1 dừng (D-011). Epic này còn theo dõi Gate 4 (Plan)
- **Origin:** [PRO-001](../../proposal/PRO-001.md) §4.6, owner chấp thuận ngày 2026-10-29
- **North star:** Toàn bộ tài liệu cấp dự án trong [`Docs/`](../../../Docs/README.md); Epic này chỉ theo dõi công việc tạo ra các tài liệu đó, không sao chép lại nội dung
- **Phases:** Không tạo các thư mục con Charter, Discover, De-risk trong Epic — tài liệu [Clarify](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), Discover và De-risk cấp dự án chính là các phase này
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** Chưa có
- **Dependencies:** Không có

---

## 1. Decisions already made (Quyết định đã chốt)
1. Quản lý và theo dõi Gates 1–4 dưới dạng Epic này ([PRO-001](../../proposal/PRO-001.md) §5, quyết định 2).

## 2. Goals — measurable (Mục tiêu đo lường được)
| Chỉ số (Metric) | Hiện tại (2026-11-02) | Khi Epic hoàn thành |
| :-- | :-: | :-: |
| Số Gate đã pass | 2 / 4 (Gate 1 & Gate 2 đã pass) | 4 / 4 |
| Câu hỏi của owner còn mở cho Gate 1 | 0 | 0 |
| Vùng chưa rõ G1–G7 có dữ liệu kiểm chứng | 7 / 7 (G1–G7 có kết luận đầy đủ) | 7 / 7 |
| Roadmap các Epic cho Gates 5–6 | Chưa có | Đã viết trong tài liệu Plan |

Ngày 2026-10-29, qua 2 vòng trả lời của owner, các câu hỏi cho Gate 1 đã được giải quyết hoặc chuyển tiếp sang gate phù hợp (Q-005, Q-009). Ngày 2026-11-02, dự án chuyển sang solo owner; đóng Q-010. Ngày 2026-11-02, Gate 1 (Clarify) được owner phê duyệt; Q-011 chốt chọn nhóm ad-revenue.

## 3. Child tasks, ordered by risk (Danh sách Task con sắp xếp theo rủi ro)
Chỉ lập kế hoạch chi tiết cho gate kế tiếp. B, C và D được chia nhỏ khi gate phía trước hoàn thành.

| Id | Task | Phụ thuộc vào | Mức độ rủi ro | Trạng thái |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-001A](completed/EPIC-001A_clarify.md) | Clarify — Hiến chương dự án được phê duyệt (Gate 1) | Không | 🟡 | ✅ Done (2026-11-02) |
| [EPIC-001B1](completed/EPIC-001B1_competitors-genres.md) | Discover — Nghiên cứu đối thủ & thể loại câu chuyện (G1, G2, G5, G7) | EPIC-001A | 🟡 | ✅ Done (2026-11-02) |
| [EPIC-001B2](completed/EPIC-001B2_system-thinking.md) | Discover — System Thinking: Toàn cảnh kiến trúc hệ thống 2 chiến lược | EPIC-001B1 | 🟡 | ✅ Done (2026-11-02) |
| [EPIC-001B3](completed/EPIC-001B3_ai-tools.md) | Discover — Benchmark công cụ AI & chi phí cho ngách AMN-1 (G4, C2, A4) | EPIC-001B2 | 🔴 | ✅ Done (2026-11-02) |
| [EPIC-001B4](completed/EPIC-001B4_youtube-policies.md) | Discover — Chính sách YouTube, Bản quyền & Nhãn AI (C5, A1, A2, R-2) | EPIC-001B3 | 🔴 | ✅ Done (2026-11-02) |
| [EPIC-001C1](cancelled/EPIC-001C1_pilot-dossier-fact.md) | De-risk — Bảng dữ kiện có nguồn vụ Bạch Ngân 22/5/2021 (Spike S-1 v3, R-8, A4) | EPIC-001B4 | 🔴 | ❌ Cancelled (D-011: bỏ AMN-1) |
| [EPIC-001C2](cancelled/EPIC-001C2_pilot-script-voice.md) | De-risk — Biên kịch tiếng Anh 3 hồi & Thuyết minh ElevenLabs (Spike S-2, R-1, R-6) | EPIC-001C1 | 🔴 | ❌ Cancelled (D-011: bỏ AMN-1) |
| [EPIC-001C3](cancelled/EPIC-001C3_pilot-map-visual.md) | De-risk — Sa bàn 3D Google Earth & Visual AI (Spike S-3, R-2, C1) | EPIC-001C2 | 🔴 | ❌ Cancelled (D-011: bỏ AMN-1) |
| [EPIC-001C5](completed/EPIC-001C5_pilot-brief-and-script-audit.md) | De-risk — Pilot brief và đối chiếu kịch bản S-2 với các yêu cầu đã có | EPIC-001C3 | 🟠 | 🟢 Done |
| [EPIC-001C4](cancelled/EPIC-001C4_pilot-assembly-timebox.md) | De-risk — Dựng phim DaVinci, đo đạc C3 & thẩm định YouTube (Spikes S-4, S-5) | EPIC-001C3 | 🔴 | ❌ Cancelled (D-011: bỏ AMN-1) |
| [EPIC-001C6](cancelled/EPIC-001C6_rescore-niches-visual-cost.md) | Discover — Chọn ngách lần 2 sau khi bỏ AMN-1 (D-011, AMN-4 Chinese History Retold) | D-010 | 🔴 | ❌ Cancelled (thay bằng EPIC-002) |
| EPIC-001D | Plan — Xác lập milestones và roadmap các Epic (Gate 4) | Ít nhất một ngách qua Gate 3 (De-risk theo ngách) và owner chọn ngách (G1) | 🟡 | Planned, chưa chia nhỏ |

## 4. Phase exit criteria (Tiêu chí thoát giai đoạn)
| Phase | Kết quả bắt buộc | Bằng chứng yêu cầu để đóng |
| :--- | :--- | :--- |
| Gate 1 Clarify | The owner phê duyệt Charter | [Approach §5](../../../Docs/Project-Management/Initiation-phase/Approach.md#5-gates-and-exit-criteria), dòng Gate 1; bảng Approvals (Passed 2026-11-02) |
| Gate 2 Discover | Mọi Discover item đều có kết luận hoặc chuyển giao sang De-risk | [Docs/README.md#3-approvals](../../../Docs/README.md#3-approvals) (Passed 2026-11-02) |
| Gate 3 De-risk | Mọi rủi ro mức độ Very High đều có kết luận từ spike hoặc phương án xử lý được phê duyệt | Approach §5, dòng Gate 3 |
| Gate 4 Plan | Đã thiết lập Milestones và roadmap các Epic dựa trên dữ liệu Gate 3 | Approach §5, dòng Gate 4 |

## 5. Out of scope
Sản xuất video xuất bản chính thức, thiết lập channel và vận hành quy trình sản xuất hàng loạt: các công việc này thuộc về các Epic do Gate 4 lập kế hoạch.

## Notes (Ghi chú, mới nhất lên đầu)
- **2026-11-02** — Owner duyệt vụ Bạch Ngân (D-005). Lập S-1 v3: 37 dòng dữ kiện có nguồn từ báo cáo điều tra chính thức, đối chiếu với Sixth Tone và Wikipedia. Chờ owner mở bản gốc và xem video tham khảo. Kịch bản S-2 và preset S-3 làm lại cho vụ mới.
- **2026-11-02** — Owner bỏ vụ Ngao Thái 5/2021 (D-004 thay D-003). Đề xuất vụ Bạch Ngân 22/5/2021 (báo cáo điều tra chính thức của tỉnh Cam Túc) ở S-1 §8; chờ duyệt (Q-013). Kịch bản S-2 và bản đồ S-3 sẽ phải làm lại cho vụ mới.
- **2026-11-02** — Đối chiếu S-1 với 4 bài báo 2021 (SRC-32..35): bảng dữ kiện mâu thuẫn với nguồn, S-1 Failed, A4 False. Kịch bản S-2 phải viết lại phần sự vụ. Chờ owner chọn: giữ vụ này với dữ kiện thật hay đổi vụ khác (Q-012).
- **2026-11-02** — Rà soát: mở lại EPIC-001C1, C2, C3. Spike S-1 hạ về Inconclusive (bảng dữ kiện chưa đối chiếu nguồn có link); S-2, S-3 hạ về Blueprint Ready (chưa có file thật; các "số đo" trước đó là ước lượng). C3 = 14 giờ/tuần được owner xác nhận.
- **2026-11-03** — Ghi nhận khoảng trống: chưa có quy trình làm video; thêm EPIC-001C5 (pilot brief và đối chiếu S-2), D-007 (độ dài pilot), Q-015 (TRF-3).
- **2026-11-02** — Triển khai EPIC-001C4 (Spikes S-4, S-5): Đã hoàn thành bộ blueprint kịch bản, prompt và thông số kỹ thuật; task đang ở trạng thái In Progress chờ chủ sở hữu dự án thao tác trên máy tính để thu thập vật chứng thực tế (Audio, Visual, DaVinci project, YouTube Studio check).
- **2026-11-02** — Hoàn thành EPIC-001C3 (Spike S-3): Chuẩn hóa 3 presets 3D Earth hoàn thành trong 45 phút có attribution, lập catalog prompt visual AI điện ảnh và xác nhận 100% tài nguyên sạch qua kiểm toán 3 thư mục. Khởi động EPIC-001C4 (Dựng timeline DaVinci, đo đạc quỹ thời gian C3 và thẩm định YouTube Studio).
- **2026-11-02** — Hoàn thành EPIC-001C2 (Spike S-2): Biên kịch 3 hồi 2.348 từ, kiểm toán từ vựng LEX-1..5 và thông số voiceover -14 LUFS.
- **2026-11-02** — Hoàn thành EPIC-001C1 (Spike S-1): Khóa cứng Bảng Fact Freeze Table chi tiết từng giờ vụ thảm họa Ngao Thái Xuyên Việt 2021, tỷ lệ ảo giác = 0%. Bắt đầu EPIC-001C2 (Spike S-2: Viết kịch bản tiếng Anh 3 hồi & Lồng tiếng ElevenLabs).
- **2026-11-02** — Gate 2 (Discover) đã pass: Chủ sở hữu dự án phê duyệt nghiệm thu toàn bộ 4 task Discover (B1–B4); chính thức kích hoạt Gate 3 (De-risk Phase).
- **2026-11-02** — Hoàn thành EPIC-001B4: Thiết lập Quy chuẩn chuyển hóa 4 lớp, Kỷ luật 3 nguồn tài nguyên sạch, Ma trận nhãn AI và Sổ tay từ khóa an toàn bảo vệ Đô la Xanh. Toàn bộ 4 task Discover (B1–B4) đã hoàn thành, chuẩn bị đóng Gate 2.
- **2026-11-02** — Hoàn thành EPIC-001B3: Benchmark 25 giải pháp AI, giải quyết 5 bài toán cốt lõi, dự toán chi phí Lean ($22/tháng) vs Pro ($53/tháng) và thiết lập 6 phác đồ TR-06 đến TR-11. Khởi động EPIC-001B4 về chính sách YouTube & bản quyền.
- **2026-11-02** — Hoàn thành EPIC-001B1: Dữ liệu thực tế về kênh đối thủ và so sánh RPM đã được ghi vào Discover.md.
- **2026-11-02** — Gate 1 đã pass: Hiến chương Clarify được owner phê duyệt; EPIC-001A đánh dấu hoàn thành.
- **2026-11-02** — Chuyển đổi sang solo owner; loại bỏ partner, đóng Q-010.
- **2026-10-29** — Khởi tạo Epic; bắt đầu EPIC-001A.
