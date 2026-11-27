# D-161 — Nâng cấp Tầng 1 (`WORKFLOW_01`) & đồng bộ hệ thống 3 quy trình × 8 tầng theo kiểm toán quy trình biên tập

- **Ngày quyết định:** 2026-11-27
- **Trạng thái:** Accepted
- **Người quyết định:** The owner (`Nathan Tran` — *"OWNER APPROVAL — DOCUMENTARY SYSTEM LAYER 1 UPGRADE: Đồng ý triển khai kế hoạch [Đợt 0] + P1, giữ nguyên kiến trúc 3 Processes × 8 Layers theo D-141. P2 đưa vào backlog, chưa triển khai đồng thời."* + chốt 3 quyết định và bộ yêu cầu `A–K`, chat 2026-11-27)
- **Phạm vi:** Hệ thống dùng chung `Docs/Documentary-System/common/`, `Docs/Documentary-System/niche-template/`, thư mục hướng dẫn trợ lý `.agents/skills/` và Tầng 0 của cả 3 ngách đang hoạt động (`AMN-8`, `AMN-13`, `AMN-14`). Các hạng mục mở rộng hàng loạt (`P2`) tách sang [TASK-011](../../Tasks/backlog/TASK-011_p2-series-ledger-cost-and-analytics-feedback.md).

---

## 1. Bối cảnh & Chẩn đoán Gốc

Đối chiếu [WORKFLOW_01_EDITORIAL_DIRECTION.md](../Documentary-System/common/workflows/P1_editorial-and-evidence/WORKFLOW_01_EDITORIAL_DIRECTION.md) với các kịch bản thực tế ở Tầng 5 (`Who Controlled the Village?`, `How Persian Art Hid Inside Tang China & Nara Japan`) cho thấy nhiều lỗi sai ở Tầng 5 bắt nguồn ngay từ Tầng 1:
1. Quy tắc `[RULE-01-PARADOX]` ép 100% đề tài phải có *Cognitive Paradox* 3 vế và ví dụ hiệu chuẩn (`Strategic Hamlet`) tự giả định *Default Viewer Belief* không có nguồn chứng minh, thúc đẩy hiện tượng *forced paradox* và tự bịa niềm tin khán giả.
2. Tầng 1 chưa có `Preliminary Evidence Ledger` (`PRE-SRC-xx`), nhưng lại yêu cầu trích `SRC-n` / `F-n` trước khi Tầng 2 mở `02_SOURCE_DOSSIER.md`; đồng thời thiếu hợp đồng bàn giao nghiên cứu (`Research Handoff Contract`), tiêu chí phản chứng (`Disconfirmation Criteria`) và ngân sách nghiên cứu (`Research Budget`).
3. Thước đo `LONG-FIT` (`>= 3` tầng nhân quả) và trần tiêu đề `<= 55` ký tự bị khóa dạng nhị phân (`MUST`), dẫn tới nguy cơ độn nội dung hoặc loại bỏ câu chữ chính xác.
4. Thiếu `Audience Contract` tách bạch *Channel / Subject Familiarity* và *Language Accessibility*, thiếu sàng lọc `Visual Feasibility` chiến lược (`VISUAL-UNKNOWN` vs `VISUAL-BLOCKED`), và thiếu trạng thái cổng đa trị cho `QG-1` (`CONDITIONAL PASS`, `HOLD`, `PIVOT`, `REJECT`).
5. Một số cơ chế đã có sẵn ở các tầng khác (`AA-01`..`AA-24` ở [D-160](D-160_channel-wide-audience-assumption-audit-aa01-to-aa12.md), `Backtrack Reset` ở [QUALITY_GATES_QG0_TO_QG8.md](../Documentary-System/common/gates/QUALITY_GATES_QG0_TO_QG8.md) §1.2, kiểm tra quyền `T1–T6` ở [WORKFLOW_02](../Documentary-System/common/workflows/P1_editorial-and-evidence/WORKFLOW_02_RESEARCH_AND_EVIDENCE.md)) cần được giữ **nguồn chân lý duy nhất** (*One Source of Truth*), không nhân bản thành hệ thống song song ở Tầng 1.

---

## 2. Quyết định đã được Owner phê duyệt

1. **Giữ nguyên kiến trúc 3 quy trình × 8 tầng ([D-141](D-141_three-process-8-layer-documentary-system.md)) và chỉ triển khai Đợt ưu tiên 0 + P1 thành một đợt chuyển đổi nhất quán; đưa P2 vào backlog ([TASK-011](../../Tasks/backlog/TASK-011_p2-series-ledger-cost-and-analytics-feedback.md)):**
   - Đồng bộ đồng loạt `common/`, `niche-template/`, `.agents/skills/` và Layer 0 của `AMN-8`, `AMN-13`, `AMN-14`. Không dùng quy trình mới cho sản xuất khi các luật đang hoạt động còn mâu thuẫn nhau.
2. **Thay `QG-1` nhị phân bằng 6 trạng thái (`PASS` / `CONDITIONAL PASS` / `REVISE` / `HOLD` / `PIVOT` / `REJECT`):**
   - `CONDITIONAL PASS` chỉ cho phép Tầng 2 nghiên cứu có giới hạn trong phạm vi điều kiện đã ghi rõ (`chưa giải quyết`, `tầng chịu trách nhiệm`, `bằng chứng cần thu`, `tiêu chí đạt`, `hành động nếu không đạt`). **Cấm chuyển sang Tầng 3 (`03_DIRECTOR_BLUEPRINT.md`) khi điều kiện bắt buộc chưa được giải quyết.**
   - Tách tiêu chí `QG-1` thành 3 nhóm (`Hard Compliance` / `Editorial Judgment` / `Unresolved Uncertainty`), bỏ cơ chế tự kiểm ép mọi câu trả lời phải là `Yes`.
3. **Bảo toàn nguyên tắc *"Không bóp cổ đạo diễn"* (`D-141`) & định nghĩa lại `VISUAL-BLOCKED`:**
   - `Production Complexity` (`LOW / MEDIUM / HIGH / UNKNOWN`) là chỉ số hỗ trợ Owner cân đối ưu tiên đầu tư trong bảng *Trade-off*, không phải lý do để Tầng 1 áp đặt hoặc cấm tầm nhìn đạo diễn ở Tầng 3.
   - Bổ sung `VISUAL-UNKNOWN` (chưa nghiên cứu đủ — cấm coi việc chưa tìm thấy hình là bằng chứng hình không tồn tại). Chỉ gắn `VISUAL-BLOCKED` khi không có phương án minh họa trung thực, hợp lệ về quyền sử dụng và phù hợp các giới hạn đã được Owner phê duyệt.
4. **Thay `RULE-01-PARADOX` bằng `RULE-01-NARRATIVE-ENGINE` & bổ sung Counter-Evidence:**
   - Cho phép 10 cơ chế dẫn chuyện (*Cognitive Contradiction*, *Historical Mystery*, *Object Discovery*, *Human Conflict*, *Transformation*, *Hidden Mechanism*, *Historical Journey*, *Comparative Discovery*, *Consequence & Stakes*, *Survival & Preservation*) và dạng *Hybrid* như công cụ biên tập (không phải bảng chấm điểm bắt buộc 10 dòng). Khi chọn *Cognitive Contradiction* vẫn áp dụng đủ cấu trúc 3 vế; không bịa nghịch lý khi chủ đề không có.
   - Bổ sung `MANDATORY COUNTER-EVIDENCE` và `REQUIRED CONTEXT` vào `RULE-01-RAZOR`.
   - `Format Fit` dựa trên chiều sâu tự nhiên, mật độ bằng chứng, độ đa dạng hình ảnh và `Padding Risk` + `ESTIMATED_NATURAL_RUNTIME` tạm tính; bỏ điều kiện cứng `>= 3` bước ngoặt cho `LONG-FIT`.
   - Tiêu đề `<= 55` ký tự và `no unnecessary/unexplained jargon` chuyển sang mức khuyến nghị ưu tiên (`SHOULD`), cho phép ngoại lệ có lý giải rõ ràng; đánh giá Câu hỏi 5 theo đúng định dạng được chọn; ghi nhận `Performance Confidence: Unvalidated` khi chưa có số đo kênh.
5. **Chuyển `Default Viewer Belief` thành `Audience Contract` & `Audience Starting Point`:**
   - Phân biệt `Channel Familiarity`, `Subject Familiarity` và `Language Accessibility`; ghi rõ *khán giả mới (`cold viewer`) không đồng nghĩa với người không biết gì (`zero knowledge`)*. Không mặc định `International-EN` là khán giả phương Tây, và không mặc định `Domestic-VN` biết sẵn mọi bối cảnh Việt Nam.
   - Truyền `Audience Contract` xuống Tầng 3, 4, 5 và gắn `Viewer Value` (*Click / Viewing / Payoff / Memory / Channel Value*) + `Takeaway Insight` cụ thể, có căn cứ chứng cứ.
6. **Chuẩn hóa `Preliminary Evidence Ledger`, `Research Handoff Contract` & Vòng đời Packaging:**
   - Tầng 1 chỉ giữ `Preliminary Evidence Ledger` gọn (`PRE-SRC-xx`), và Tầng 2 kế thừa/ánh xạ trực tiếp `PRE-SRC-xx -> SRC-nnn` (không tạo 2 sổ nguồn song song).
   - Bổ sung `RESEARCH BUDGET`, `RESEARCH STOP CONDITIONS`, `ESCALATION CONDITIONS` và `DISCONFIRMATION CRITERIA` vào bàn giao sang Tầng 2.
   - Phân biệt `PACKAGING-CANDIDATE` (Tầng 1) → `PACKAGING-EVIDENCE-COMPATIBLE` (Tầng 2) → `PACKAGING-LOCKED` (Tầng 3/`HG-1` — khóa cho phiên bản hiện tại, không bất biến). Tách *Editorial Packaging Change* (kích hoạt kiểm tra lại bằng chứng/mạch truyện) khỏi *Marketing-only Change* (chỉ chỉnh diễn đạt/bố cục mà giữ nguyên lời hứa).
7. **Chính sách chuyển đổi cho các video hiện có (Migration Strategy):**
   - `Topic Pool`: dùng quy trình mới.
   - Đang ở `Tầng 1–2`: ưu tiên chuyển sang quy trình mới.
   - Đang ở `Tầng 3–5`: đánh giá tác động trước khi chuyển.
   - Đang ở `Tầng 6–8`: chỉ sửa lỗi có ảnh hưởng thực tế.
   - `Đã xuất bản`: không tự động chuyển đổi.
   - **Thay đổi cấu trúc biểu mẫu (`schema/template`) không đồng nghĩa với hủy hiệu lực nội dung (`content invalidation`)**: không tự động đánh dấu `STALE` hàng loạt video cũ chỉ vì thêm trường phiên bản/siêu dữ liệu.

---

## 3. Hệ quả

- Cập nhật `Docs/Documentary-System/common/` (`WORKFLOW_01`..`08`, `QUALITY_GATES_QG0_TO_QG8.md`, templates `01`..`08`, `Publish-Pack`, `TRACKING`), `niche-template/` (`00_PROJECT_CONSTITUTION`, `01_EDITORIAL_RULES`, `Topic-Pool`), `.agents/skills/` (`set-editorial-direction`, `build-evidence-ledger`, `design-director-blueprint`, `architect-story`, `review-preproduction`, `validate-production`, `publish-video`) và Layer 0 của `AMN-8`, `AMN-13`, `AMN-14`.
- Giữ nguyên lịch sử các Decision Record từ `D-001` đến `D-160` và các video đang sản xuất dở ở Tầng 6–8 theo chính sách Migration.
- Thực thi kiểm tra tĩnh (`check_docs.py`, `status_page.py`, đối chiếu tham chiếu chéo) và kiểm thử hành vi (*behavioral dry-run* trên 15 kịch bản hồi quy + 3 tập thử `AMN-8`, `AMN-13`, `AMN-14`) trước khi áp dụng cho video mới.
