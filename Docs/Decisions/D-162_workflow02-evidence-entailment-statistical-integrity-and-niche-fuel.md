# D-162 — Nâng cấp Tầng 2 (`WORKFLOW_02`), `GUIDE_EVIDENCE_AUDITING` & `02_SOURCE_DOSSIER`: *Source Entailment*, toàn vẹn thống kê, *Niche-Adaptive Storytelling Fuel* & `QG-2` đa trạng thái

- **Ngày quyết định:** 2026-11-27
- **Trạng thái:** Accepted
- **Người quyết định:** The owner (`Nathan Tran` — *"fix theo review `# REVIEW — WORKFLOW-02: RESEARCH & EVIDENCE LEDGER` [Verdict: KEEP ARCHITECTURE — TARGETED REVISION REQUIRED]"*, chat 2026-11-27)
- **Phạm vi:** Tầng 2 (`WORKFLOW_02_RESEARCH_AND_EVIDENCE.md`, `02_SOURCE_DOSSIER.template.md`, `GUIDE_EVIDENCE_AUDITING.md`, `QUALITY_GATES_QG0_TO_QG8.md`), quy chuẩn bằng chứng ngách (`niche-template/rules/02_EVIDENCE_RULES.template.md` và `AMN-8`, `AMN-13`, `AMN-14`), các kỹ năng & workflow hạ nguồn dẫn chiếu quy tắc Tầng 2 (`build-evidence-ledger`, `design-director-blueprint`, `write-script`, `edit-narration`, `adapt-video-vietnamese`, `review-preproduction`, `WORKFLOW_03`/`05`/`06`/`07`, mẫu `03`/`05`/`07`). Các hạng mục mở rộng `P2` tách sang [TASK-012](../../Tasks/backlog/TASK-012_p2-evidence-reuse-dedup-and-effort-tracking.md).

---

## 1. Bối cảnh & Chẩn đoán Gốc

Đối chiếu [WORKFLOW_02_RESEARCH_AND_EVIDENCE.md](../Documentary-System/common/workflows/P1_editorial-and-evidence/WORKFLOW_02_RESEARCH_AND_EVIDENCE.md) với thực tế kịch bản và yêu cầu giữ cá tính riêng cho từng ngách (`AMN-8`, `AMN-13`, `AMN-14`) cho thấy hai vấn đề cấu trúc dù kiến trúc Tầng 2 nền tảng đúng hướng:
1. **Truy vết nguồn (`Traceability`) chưa đồng nghĩa với chứng minh hợp lệ (`Entailment`):** Bảng chứng cứ trước đây kiểm tra việc *có mã `SRC-nn`* tốt hơn việc kiểm tra *nguồn thực sự chứng minh được điều gì và không chứng minh được gì*, thiếu trường ranh giới phạm vi (`Scope Boundary`), giới hạn chứng cứ (`Evidence Limitation`), kiểm tra tính độc lập của nguồn (`Source Independence`), phê bình nguồn sơ cấp, định nghĩa tử số/mẫu số cho số liệu thống kê, và kỷ luật diễn giải *"không thấy trong mẫu khảo sát ≠ chưa từng tồn tại"*.
2. **Chất liệu kể chuyện (`Storytelling Fuel`) đồng nhất hóa giữa các ngách & chỉ số cứng:** Yêu cầu mặc định mọi video phải trích lời nhân chứng + tương phản vật lý gây gượng ép cho ngách giải thích cơ chế (`AMN-14`) hoặc hiện vật khuyết danh (`AMN-8`), trong khi chưa đọc danh mục *Priority Storytelling Fuel* từ Tầng 0 của từng ngách; đồng thời một số quy tắc mang tính nhị phân/lệch thông số (`<= 5 từ Spoken Alias` cứng, `4–8` / `25–40+` như hạn mức đóng cổng, `🟢/🔴` gộp các trạng thái pháp lý khác nhau, `>= 1080px` short-edge vs width, và `QG-2` nhị phân).
3. **Giữ nguồn chân lý duy nhất (*One Source of Truth*):** Kiểm toán hậu nguồn câu chữ ở Tầng 5/7 vẫn dùng [GUIDE_VOICEOVER_WRITING.md §2b](../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md) (`AA-01`..`AA-24`, [D-160](D-160_channel-wide-audience-assumption-audit-aa01-to-aa12.md)); Tầng 2 cung cấp đầu vào có ranh giới sạch từ gốc, không nhân bản bộ quy tắc `AA` hay làm phình biểu mẫu.

---

## 2. Quyết định triển khai (Đợt ưu tiên 0 + P1)

1. **Chuyển `[RULE-02-EVIDENCE]` sang *Source Entailment & Epistemic Boundary* (`NO SUPPORTING EVIDENCE = NO ASSERTION AS FACT`):**
   - Bổ sung vào `Table 2` của `02_SOURCE_DOSSIER.template.md` cột **`Loại & Khả năng chứng minh (Claim Nature · Entailment · Scope Boundary · Limitation)`** (tích hợp gọn, không tạo 30–40 cột rời) và **`Archive Status`** trên `Table 1` (`DISCOVERED → RETRIEVED → LOCAL STORED / PERMALINK LOCKED → VERIFIED FOR CLAIM`).
   - Phân biệt 4 trạng thái nhận thức: *được nguồn chứng minh trực tiếp*, *khoảng trống chưa có bằng chứng (`Gap/Unknown`)*, *bằng chứng bác bỏ (`Disconfirmed`)*, và *vắng mặt trong mẫu khảo sát (`Not Established` — cấm suy diễn thành phủ định toàn cầu)*.
2. **Toàn vẹn thống kê, độc lập nguồn & sửa phân loại có kiểm soát:**
   - Với mọi mệnh đề định lượng (số đếm, phần trăm, tỷ trọng ngân sách, tỷ lệ), ghi gọn *tử số, mẫu số/đơn vị, Gross vs. Net, mốc thời gian cắt số liệu, tính chất ước tính/khảo sát vs. kiểm đếm*, cấm so sánh hai bộ số khác định nghĩa nếu không hiệu chuẩn.
   - Chống đếm trùng nguồn phụ thuộc cùng một hồ sơ gốc (`Source Independence`), bổ sung đánh giá thiên kiến/bối cảnh ra đời nguồn sơ cấp, và cho phép chỉnh hạng `F/I/H/U` có kiểm soát ngay trong Tầng 2 trước khi đóng `QG-2` (hoặc qua `Backtrack`) mà vẫn giữ nguyên `Level Freezing` ở Tầng 3–8.
3. **Quyền sử dụng đa trạng thái, *Visual Evidence Role* & `T4/T5` ngôn ngữ thị giác chính:**
   - Giữ biểu tượng `🟢/🔴` tương thích công cụ và chuẩn hóa 5 trạng thái: `CLEARED` (`🟢`), `CLEARED WITH CONDITIONS` (`🟢`), `UNVERIFIED` (`🔴`), `PERMISSION REQUIRED` (`🔴`), `BLOCKED` (`🔴`); tách *quyền tham khảo nghiên cứu* khỏi *quyền xuất bản tư liệu*.
   - Thêm *Vai trò & Biến đổi hình ảnh* (`Direct Proof / Comparative Reference / Contextual / Explanatory` + `Raw / Crop / Annotation / Restored / Synthesized`), hợp nhất thước đo độ phân giải cắt khung `9:16` hiệu dụng, chuyển `4–8` / `25–40+` thành mức tham chiếu lập kế hoạch theo *Visual Storytelling Coverage*, và công nhận `T4-EXPLANATORY` / `T5-RECONSTRUCTION` là ngôn ngữ thị giác chính cho ngách giải thích cơ chế (`AMN-14`).
4. **Niche-Adaptive *Storytelling Fuel*, *Spoken Alias* linh hoạt & Cổng `QG-2` đa trạng thái:**
   - `Sub-table 2.1` cho phép `N/A` có giải trình đối với trích dẫn nhân chứng (khi dùng phải giữ bối cảnh/lập trường người nói) và đọc nhóm *Priority Storytelling Fuel* từ `02_EVIDENCE_RULES.md` của từng ngách (`AMN-8` vật chất/lai lịch/công năng/bất định giám tuyển; `AMN-13` nhân chứng/dân sự/đối lập góc nhìn/ràng buộc vận hành; `AMN-14` cơ chế/nhân-quả/so sánh quy mô/điều kiện biên/hiểu lầm phổ biến).
   - *Spoken Attribution Alias*: giữ ngưỡng `<= 5 từ` làm mục tiêu khuyến nghị (`SHOULD`), cho phép mở rộng 6–8 từ hoặc gán theo nhóm câu khi rút gọn quá mức làm mờ chủ thể/thời điểm.
   - Thay `QG-2` nhị phân bằng 6 trạng thái từ [QUALITY_GATES_QG0_TO_QG8.md](../Documentary-System/common/gates/QUALITY_GATES_QG0_TO_QG8.md) (`PASS / CONDITIONAL PASS / REVISE / HOLD / PIVOT / REJECT`), bảo vệ quyền sáng tạo của Đạo diễn ở Tầng 3 và phân định thẩm quyền `Reverse Sync`.
5. **Tách các hạng mục `P2` sang backlog ([TASK-012](../../Tasks/backlog/TASK-012_p2-evidence-reuse-dedup-and-effort-tracking.md)):** Tái sử dụng & chống trùng lặp nguồn liên tập (`Evidence/` index), theo dõi effort nghiên cứu thực tế, và kiểm toán mức độ sử dụng siêu dữ liệu Tầng 2 ở hạ nguồn.

---

## 3. Hệ quả

- Áp dụng đồng bộ bản nâng cấp Tầng 2 trên `common/`, `niche-template/`, `02_EVIDENCE_RULES.md` của `AMN-8`/`AMN-13`/`AMN-14`, và các hướng dẫn thực thi (`.agents/skills/`) / workflow hạ nguồn có tham chiếu quy tắc Tầng 2; tuân thủ chính sách Migration của [D-161](D-161_layer1-editorial-direction-upgrade-and-system-sync.md) đối với các video đang chạy dở.
- Kiểm chứng tĩnh (`status_page.py`, `check_docs.py`, `init_video.py`, kích thước tệp trong `.agents/skills/` `<= 15 KB`, quét tham chiếu chéo) và kiểm thử hành vi trên các ca hồi quy thực tế (*Strategic Hamlet*, *Persian Art*, *Gigaku Mask*, *Indochina Opium*, *AMN-14 Mechanism & `T4/T5`*, cổng `CONDITIONAL PASS / HOLD`).
