# EPIC-017D — Xây dựng Quy trình 3 (Sản xuất & Kiểm định: `WORKFLOW_07`, `WORKFLOW_08`) và Hướng dẫn Viết Lời kể (`GUIDE_VOICEOVER_WRITING`)

**Status:** 🟢 Done
**Source:** Owner, chat 2026-11-18, ghi ở [D-141](../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md)
**Risk:** 🟡 — cần thiết lập kỷ luật phản biện 5 vai độc lập có phân tích Trade-off và nguyên tắc phòng Sản xuất phục vụ ý đồ của Đạo diễn
**Size:** M — 2 tệp quy trình chuẩn 9 mục và 1 tệp hướng dẫn chuyên môn
**Epic:** [EPIC-017](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-017B](EPIC-017B_process-2-directing-and-creation-workflows.md), [EPIC-017C](EPIC-017C_process-1-editorial-and-evidence-workflows.md)

---

## 1. Context and problem

### 1.1 Context
Quy trình 3 (Production & Quality Control) đảm nhiệm hai việc: (1) Phản biện độc lập toàn bộ bản thiết kế và kịch bản qua 5 góc nhìn chuyên môn trước khi tốn công sản xuất nặng (Tầng 7); và (2) Hiện thực hóa kỹ thuật bản vẽ của Đạo diễn (săn tư liệu, vẽ đồ họa, nâng cấp `vidkit`, thu giọng, dựng `.mp4`) rồi kiểm định thực tế (Tầng 8).

### 1.2 Core problems (PRB-6, PRB-7)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-6 | Phản biện chỉ chấm điểm chung chung hoặc chỉ ra lỗi mà không nêu tác động lên khán giả và đánh đổi (trade-off) khi sửa | Chưa bắt buộc cấu trúc 5 vai phản biện và 6 trường phân tích cho mỗi phát hiện lỗi | O4, AC5, R-17 |
| PRB-7 | Khâu sản xuất kỹ thuật tự ý cắt bớt hoặc làm nghèo ý đồ hình ảnh của Đạo diễn vì lười tìm tư liệu hoặc ngại nâng cấp công cụ | Chưa quy định rõ trách nhiệm của phòng Sản xuất là tìm cách hiện thực hóa Blueprint trước, chỉ thương lượng khi bất khả kháng về pháp lý/vật lý | O2, O4, AC3 |

## 2. Evaluation criteria (CR-6, CR-7)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-6 | Báo cáo phản biện 5 vai có chiều sâu và quyết định cổng rõ ràng | `07_REVIEW_REPORT.md` đánh giá qua đủ 5 vai (*Executive Producer, Documentary Director, Story Editor, Historian/Fact Checker, Audience Editor*); 100% lỗi có đủ 6 trường (kèm *Trade-off*); kết luận rõ `PASS / REVISE / BLOCKED` | PRB-6 |
| CR-7 | Quy trình hiện thực hóa kỹ thuật và kiểm định bản dựng thực tế | `WORKFLOW_08_PRODUCTION_VALIDATION.md` bao phủ trọn vẹn từ việc hiện thực hóa `assets/`, `clips/`, `produce/`, `publish/` đến checklist 9 câu hỏi kiểm định bản dựng thật (`08_FINAL_QC.md`) | PRB-7 |

## 3. Acceptance criteria
- [x] 1. Viết `WORKFLOW_07_EDITORIAL_REVIEW.md` (chuẩn 9 mục) quy định phiên phản biện độc lập với 5 vai, mẫu 6 trường cho mỗi lỗi (*Vị trí, Vấn đề & Cơ chế gốc, Hệ quả nếu giữ nguyên, Đề xuất sửa, Đánh đổi (Trade-off) của việc sửa, Trạng thái*), và điều kiện ra phán quyết `PASS / REVISE / BLOCKED`, chuẩn bị cho Cổng cứng 🔴 HG-2. (CR-6; O4, AC5)
- [x] 2. Viết `WORKFLOW_08_PRODUCTION_VALIDATION.md` (chuẩn 9 mục) quy định cách phòng Sản xuất hiện thực hóa bản vẽ của Đạo diễn (`assets/VISUAL_ASSET_LIBRARY.md`, thu âm `clips/`, dựng `produce/` bằng `vidkit`, đóng gói `publish/`) và chạy checklist 9 mục kiểm định thực tế xuất ra `08_FINAL_QC.md` trình Owner ở Human Gate 3. (CR-7; O2, AC3, C7)
- [x] 3. Viết `GUIDE_VOICEOVER_WRITING.md` trong `propose/documentary-system/common/guides/` tổng hợp kỹ thuật viết lời kể cho tai nghe, kiểm soát nhịp điệu và hướng dẫn diễn xuất giọng đọc (`05b_VOICE_PRODUCTION.md`). (CR-3; O4, AC5)

## 4. Approach
- Soạn thảo trong `propose/documentary-system/common/workflows/P3_production-and-qc/` và `common/guides/`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `propose/documentary-system/common/workflows/P3_production-and-qc/WORKFLOW_07_EDITORIAL_REVIEW.md` | Quy trình Tầng 7 |
| `propose/documentary-system/common/workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md` | Quy trình Tầng 8 |
| `propose/documentary-system/common/guides/GUIDE_VOICEOVER_WRITING.md` | Hướng dẫn viết lời kể và đạo diễn giọng đọc |

## 6. Verification
Kiểm tra đủ 9 mục trên cả 2 tệp quy trình và đủ 5 vai + 6 trường lỗi trong `WORKFLOW_07`; chạy `python3 .github/scripts/check_docs.py`.

## Notes (written when done)
Đã hoàn thành toàn bộ 3 sản phẩm của `EPIC-017D` ngày 2026-11-18:
1. `WORKFLOW_07_EDITORIAL_REVIEW.md`: Quy trình chuẩn 9 mục, cơ chế phản biện độc lập 5 vai chuyên môn (*Fact & Evidence Auditor, Narrative Critic, Director Vision Guardian, Production Viability Engineer, Platform Policy Specialist*), cấu trúc Bảng lỗi 6 trường chuẩn kèm phân tích Đánh đổi (Trade-off), điều kiện kết luận Cổng `QG-7` và chuẩn bị hồ sơ cho Owner duyệt Cổng cứng 🔴 HG-2.
2. `WORKFLOW_08_PRODUCTION_VALIDATION.md`: Quy trình chuẩn 9 mục, nguyên tắc sản xuất phục vụ ý đồ đạo diễn, các bước thu thập tài sản (`assets/`), thu âm giọng đọc (`clips/`), dựng video trên `vidkit`, đóng gói `publish/Publish-Pack.md`, và checklist kiểm tra thực tế 9 mục trên điện thoại thật (âm thanh -14 LUFS, True Peak <= -1.0 dBFS, Safe Zone) xuất ra `08_FINAL_QC.md` trình Owner phê duyệt Cổng cứng 🔴 HG-3.
3. `GUIDE_VOICEOVER_WRITING.md`: Cẩm nang chuyên sâu về nghệ thuật viết văn cho đôi tai (7 kỹ thuật vàng, một ý cho một hơi thở, không bắt tai làm toán, âm thanh hóa từ vựng), chuẩn tốc độ đọc WPM quốc tế cho bản dài và bản ngắn (Việt / Anh), cùng hệ thống ký hiệu chỉ dẫn diễn xuất giọng đọc cho `05b_VOICE_PRODUCTION.md`.
