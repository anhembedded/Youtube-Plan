# EPIC-001B2 — System Thinking: Toàn cảnh kiến trúc hệ thống 2 chiến lược

**Status:** ✅ Done (2026-11-02)
**Risk:** 🟡 — Đòi hỏi mô hình hóa chính xác các mối liên hệ tương hỗ, độ trễ dòng tiền và điểm nghẽn của hệ thống, không phỏng đoán
**Size:** M — Phân tích chuyên sâu 4 trụ cột của Systems Thinking kèm các biểu đồ Mermaid trực quan
**Epic:** [EPIC-001](../README.md)
**Gate:** Discover
**Depends on:** [EPIC-001B1](EPIC-001B1_competitors-genres.md) (Done)

---

## 1. Context and problem (Bối cảnh và Vấn đề)
Trước khi bước vào benchmark công cụ AI sản xuất video (EPIC-001B3), dự án cần tránh bẫy "Solutioning / Tool-First Thinking" (lựa chọn công cụ trước khi hiểu rõ cấu trúc hệ thống). Nếu không có bản đồ hệ thống hoàn chỉnh, việc đánh giá công cụ sẽ rơi vào tình trạng tối ưu hóa sớm (premature optimization): không biết cần bao nhiêu ảnh/phút, không biết cấu trúc kịch bản yêu cầu voice model nào, và tính toán sai ngân sách hàng tháng.

Chủ sở hữu yêu cầu áp dụng **Systems Thinking** dựa trên mô hình 4 trụ cột (*Interconnectedness, Feedback Loops, Causality & Delays, Stocks and Flows*) để vẽ bức tranh toàn cảnh cho cả 2 chiến lược: **Strategy 1 (Original Remake Asset)** và **Strategy 2 (Disposable Churn & Burn)** nhằm phát hiện mọi điểm mù (blind spots) và điểm nghẽn kỹ thuật.

## 2. Acceptance criteria (Tiêu chí nghiệm thu)
- [x] **Trụ cột 1 (Interconnectedness):** Sơ đồ tương tác phân rã đầy đủ 6 hệ thống con (Sourcing, Transformation, Media Generation, Distribution, Monetization, Identity Protection) kèm biểu đồ Mermaid.
- [x] **Trụ cột 2 (Feedback Loops):** Mô hình hóa vòng phản hồi củng cố (Reinforcing Loop R1) của Strategy 1 và vòng lặp tự hủy (Death Loop D1) của Strategy 2 kèm biểu đồ Mermaid.
- [x] **Trụ cột 3 (Causality & Delays):** Bóc tách mối quan hệ nhân quả phi tuyến và các độ trễ chí mạng: độ trễ thanh toán AdSense 21–56 ngày, độ trễ lập chỉ mục Cold Start 1–3 tháng, và độ trễ quét bản quyền của MCN.
- [x] **Trụ cột 4 (Stocks and Flows):** Bảng định lượng tích trữ (Stocks) và dòng chảy (Flows) so sánh tài sản số dài hạn vs dòng tiền chộp giật.
- [x] **System Specifications for AI Tools:** Xác định rõ bộ tiêu chí kỹ thuật đầu vào làm căn cứ chuẩn xác cho task benchmark công cụ AI (`EPIC-001B3`).
- [x] Toàn bộ tài liệu phân tích được hoàn thiện tại `Docs/Project-Management/Initiation-phase/Discover/Frameworks/System-Thinking.md` và liên kết trong `Discover.md`.

## 3. Approach (Cách tiếp cận triển khai)
1. Bóc tách 6 subsystem tạo nên chuỗi giá trị sản xuất video và kiếm tiền từ YouTube.
2. Vẽ sơ đồ luồng dữ liệu (Data & Media Flow) và sơ đồ nguyên nhân - kết quả bằng Mermaid diagram.
3. Phân tích toán học độ trễ thanh toán AdSense và cơ chế quét AI tự động để xác định điểm gãy của Strategy 2.
4. Lập bảng đối chiếu Stocks vs Flows giữa 2 chiến lược.
5. Đúc kết bộ tiêu chuẩn kỹ thuật (System Specifications) cho khâu chọn công cụ AI.

## 4. Output (Sản phẩm bàn giao)
| File hoặc vị trí | Nội dung thay đổi |
| :--- | :--- |
| `Docs/Project-Management/Initiation-phase/Discover/Frameworks/System-Thinking.md` | Tài liệu phân tích chuyên sâu Systems Thinking 4 trụ cột |
| `Docs/Case-Studies/CS-001_avoiding-tool-first-thinking-trap.md` | Case study CS-001 chuẩn STAR về bẫy Tool-First Thinking phục vụ phỏng vấn Senior PM |
| `Docs/Project-Management/Initiation-phase/Discover/Discover.md` | Cập nhật §5 và §8, liên kết chéo tới System-Thinking.md |
| `Tasks/epics/EPIC-001_project-start/TRACKING.md` | Cập nhật tiến độ task và biểu đồ Gantt |

## 5. Verification (Kiểm chứng hoàn thành)
| Tiêu chí | Nội dung kiểm tra | Kết quả |
| :--- | :--- | :--- |
| 1 | 4 trụ cột Systems Thinking được mô hình hóa đầy đủ và chính xác | Hoàn thành 2026-11-02: Đạt chuẩn 4 trụ cột trong System-Thinking.md |
| 2 | Toàn bộ biểu đồ Mermaid render chuẩn xác, không lỗi cú pháp | Hoàn thành 2026-11-02: 3 sơ đồ Mermaid render không lỗi |
| 3 | `python .github/scripts/check_docs.py` thông qua 100% với 0 lỗi | Hoàn thành 2026-11-02: 73/73 file đạt |

## Notes (Ghi chú hoàn thành)
- Phân tích Systems Thinking đã làm sáng tỏ 3 điểm đòn bẩy (Leverage Points) then chốt cho solo creator: Hook 30s đầu, gom cụm ngách (Niche Clustering) và biến đổi kịch bản gốc (C1 Transformation).
- Toàn bộ yêu cầu kỹ thuật chi tiết cho công cụ dịch, voice AI, sinh ảnh và dựng video đã được xác lập, sẵn sàng làm đầu vào cho task benchmark công cụ AI (`EPIC-001B3`).

