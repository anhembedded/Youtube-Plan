# EPIC-001B1 — Nghiên cứu kênh đối thủ & thể loại câu chuyện (G1, G2, G5, G7)

**Status:** ✅ Done (2026-11-02)
**Risk:** 🟡 — Dữ liệu về các kênh đối thủ phải được lấy trực tiếp từ nguồn sơ cấp trên internet, không dùng phỏng đoán chung chung
**Size:** M — Khảo sát các kênh thực tế tại Việt Nam và thị trường Global, so sánh các chỉ số và RPM
**Epic:** [EPIC-001](../README.md)
**Gate:** Discover
**Depends on:** [EPIC-001A](EPIC-001A_clarify.md) (Gate 1 passed)

---

## 1. Context and problem (Bối cảnh và Vấn đề)
Hiến chương dự án ([Clarify v1.3](../../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md)) yêu cầu các lựa chọn về story genre (G1), ngôn ngữ & target audience (G2), nguồn khai thác cốt truyện (G5) và cơ chế tăng trưởng (G7) phải dựa trên dữ liệu thực tế, không phỏng đoán. Owner xác nhận ngày 2026-11-02 cần thu thập dữ liệu thật trên internet (tên kênh, lượt view, lượng sub, RPM) thay vì kiến thức chung chung.

## 2. Acceptance criteria (Tiêu chí nghiệm thu)
- [x] Khảo sát ít nhất 4 channel đối thủ thực tế (Việt Nam & Global) với tên kênh, lượng subscribers, khoảng view trung bình và định dạng video đã được kiểm chứng.
- [x] Đối chiếu RPM cụ thể giữa Việt Nam ($0.10–$0.50) và Hoa Kỳ ($3.00–$11.00+) kèm nguồn dẫn.
- [x] Đánh giá tiềm năng giữ chân người xem (retention) của 3 nhóm story genre hàng đầu (Truyện Zhihu trả thù/vả mặt, Kỳ án trinh thám và Dã sử/truyền thuyết).
- [x] Ghi nhận toàn bộ phát hiện và rủi ro vào `Docs/Project-Management/Initiation-phase/Discover/Discover.md` kèm nguồn trong `Docs/README.md` §7.

## 3. Approach (Cách tiếp cận triển khai)
1. Truy vấn YouTube và các nền tảng phân tích công khai (SocialBlade, VidIQ) đối với các kênh hàng đầu về truyện Zhihu và kỳ án Trung Quốc.
2. Trích xuất số liệu thực tế: thời lượng video, tần suất upload, lượt view mỗi video, và các chỉ báo kiếm tiền (Join/Thanks/Ads).
3. Tổng hợp kết quả nghiên cứu vào `Discover.md` kèm ngày kiểm tra (SRC-11, SRC-12).

## 4. Output (Sản phẩm bàn giao)
| File hoặc vị trí | Nội dung thay đổi |
| :--- | :--- |
| `Docs/Project-Management/Initiation-phase/Discover/Discover.md` | Tài liệu nghiên cứu Gate 2 Discover baseline |
| `Docs/README.md` | Bổ sung các nguồn SRC-11, SRC-12 vào Source register |
| `Tasks/epics/EPIC-001_project-start/TRACKING.md` | Cập nhật biểu đồ Gantt và bảng theo dõi task |

## 5. Verification (Kiểm chứng hoàn thành)
| Tiêu chí | Nội dung kiểm tra | Kết quả |
| :--- | :--- | :--- |
| 1 | URL kênh đối thủ thực tế, lượng sub và view trung bình được ghi nhận | Hoàn thành 2026-11-02: Tra Án, Giải Mã Kỳ Án, M档案, Rotten Mango trong Discover §3 |
| 2 | So sánh RPM được dẫn nguồn từ số liệu sơ cấp trên web | Hoàn thành 2026-11-02: Discover §1.1, SRC-12 |
| 3 | Đánh giá 3 thể loại đối chiếu với cơ chế AVD / watch time | Hoàn thành 2026-11-02: Discover §1.2, §4 |
| 4 | `python .github/scripts/check_docs.py` vượt qua với 0 lỗi | Hoàn thành 2026-11-02: Đã verify |

## Notes (Ghi chú khi hoàn thành)
Dữ liệu thực tế từ các kênh YouTube đang hoạt động đã được tổng hợp trong `Discover.md`:
- **Các phát hiện mấu chốt:**
  1. *So sánh RPM:* RPM Việt Nam là $0.10–$0.50 ($100–$500 trên 1M view) vs RPM Hoa Kỳ là $3.00–$11.00+ ($3.000–$11.000 trên 1M view). Để đạt mốc $1.000/tháng, kênh Việt Nam cần 2M–10M view/tháng, trong khi kênh tiếng Anh chỉ cần 100K–300K view/tháng (SRC-12).
  2. *Top thể loại:* Kỳ án / Trọng án (Tra Án, Giải Mã Kỳ Án) mang lại AVD cao nhất (video 40–60 phút, 50K–250K view/video). Truyện Zhihu vả mặt mang lại lượng bình luận tranh luận và tỷ lệ lan truyền cao nhất.
  3. *Quy trình sản xuất 5 bước:* Thiết lập các thông số kỹ thuật chuẩn cho solo creator (script 1.500–2.500 từ, yêu cầu hook 30s đầu, nhạc nền BGM thấp hơn giọng đọc -15dB đến -20dB, phụ đề karaoke tương phản cao).
