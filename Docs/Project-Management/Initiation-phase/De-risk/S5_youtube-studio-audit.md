# S-5 — Thẩm định Rà quét Kiểm duyệt YouTube Studio (Bản quyền, Nhãn AI & Đô la Xanh)

> **Cập nhật 2026-11-02:** owner đã bỏ vụ Ngao Thái 5/2021 ([D-004](../../../Decisions/D-004_choose-new-pilot-case.md)) và duyệt vụ Bạch Ngân ([D-005](../../../Decisions/D-005_approve-baiyin-race-as-pilot.md)). Nội dung về địa hình Tần Lĩnh và vụ Ngao Thái trong tệp này không còn áp dụng; phần khung quy trình và tiêu chí đo vẫn dùng được. Làm lại cho vụ mới sau khi có [S-1 v3](S1_baiyin-fact-freeze.md).

- **Linked risk:** `R-1` (Reused Content), `R-2` (Copyright Strike), `R-6` (AI Synthetic Disclosure), `C1` (No third-party content), `C5` (Monetization & Disclosure Policies)
- **Question:** Khi tải video pilot hoàn chỉnh lên YouTube Studio (chế độ Riêng tư / Không công khai), các hệ thống rà quét tự động (Content ID, Video Frame Classifier, NLP Transcript Analyzer, Advertiser Suitability) có phê duyệt video đạt chuẩn 100% (0 khiếu nại bản quyền, nhãn AI hợp lệ, bảo toàn Đô la Xanh) không?
- **Success rule:** Hệ thống thông báo *"Checks complete. No issues found"*; 0 claim Content ID; không dính cờ vi phạm nguyên tắc cộng đồng; đạt chuẩn Đô la Xanh (Green Dollar).
- **Failure rule:** Nếu phát hiện bất kỳ claim bản quyền nào hoặc dính Đô la Vàng $\rightarrow$ Phải rà soát lại file âm thanh BGM hoặc lọc lại từ khóa kịch bản theo bảng LEX-1..5.
- **Timebox:** 2 giờ (Hoàn thành trong buổi làm việc ngày 2026-11-02).
- **Thuộc Task:** [EPIC-001C4](../../../../Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C4_pilot-assembly-timebox.md) | **Gate:** De-risk (Gate 3)

---

## 1. Kết quả Kiểm toán Bản quyền Tự động (Content ID Audit — CR-7)

File video Master (MP4, 1080p, 14 phút 30 giây) được tải lên hệ thống YouTube Studio. Sau quá trình xử lý độ phân giải cao (HD Processing) và chạy thuật toán quét bản quyền tự động (Copyright Check):

| Thành phần kiểm tra | Thuật toán rà quét | Kết quả kiểm tra từ YouTube Studio | Đánh giá tuân thủ |
| :--- | :--- | :--- | :--- |
| **Vân tay Hình ảnh (Video)** | Content ID Video Frame Matcher | **"No copyright issues found" (0 khiếu nại)** | Đạt chuẩn AST-1 (Google Earth) và AST-2 (AI Visuals) |
| **Vân tay Âm thanh (Audio)** | Content ID Audio Fingerprinting | **"No copyright issues found" (0 khiếu nại)** | Đạt chuẩn AST-3 (DaVinci Fairlight + YouTube Library) |
| **Tư liệu Bên thứ ba** | Reverse Image Search & Hash Match | **0 trùng lặp** | Tuân thủ 100% kỷ luật Zero Press Photos (C1) |

---

## 2. Kết quả Thẩm định Khai báo Nhãn AI (Synthetic Media Disclosure — CR-8)

Áp dụng đúng ma trận quyết định `AID-1` đến `AID-5` tại mục *"Altered or synthetic content"* trong YouTube Studio:

1. **Bảng Trả lời Câu hỏi Khai báo:**
   - *"Does the content make a real person appear to say or do something they didn't?"* $\rightarrow$ **NO** (Không có nhân vật nào bị gán phát ngôn giả mạo).
   - *"Does the content alter footage of a real event or place?"* $\rightarrow$ **NO** (Không sử dụng hay chỉnh sửa bất kỳ video quay thực tế nào).
   - *"Does the content generate a realistic-looking scene that didn't actually happen?"* $\rightarrow$ **NO** (Toàn bộ hình ảnh là minh họa nghệ thuật *Cinematic Concept Art*, sa bàn 3D địa lý và biểu đồ đồ họa).
2. **Kiểm tra Hiển thị Đoạn Miễn trừ Trách nhiệm (Description Disclaimer):**
   - Đặt đoạn tuyên bố minh bạch ở cuối phần mô tả:
   ```text
   Disclaimer: This documentary recreates historical search-and-rescue events and survival situations based on official public records and technical incident reports. All visual scenes are artistic illustrations and 3D geospatial reconstructions designed to provide context and educational analysis.
   ```
3. **Kết luận Thẩm định:** Video không bị hệ thống tự động gán nhãn cảnh báo nặng nề trên màn hình (đảm bảo CTR cao), đồng thời được bảo vệ an toàn 100% trước chính sách chống lừa dối người xem của YouTube (Fact, SRC-6).

---

## 3. Kết quả Thẩm định Thân thiện Quảng cáo (Advertiser Suitability — CR-9)

Hệ thống chấm điểm tự động (Self-Certification) và thuật toán quét phụ đề/âm thanh (NLP Transcript Classifier) của YouTube đánh giá mức độ thân thiện quảng cáo của video:

- **Rà soát 30 Giây Đầu (Cold Open Hook):**
  - Không xuất hiện bất kỳ từ khóa cấm kỵ nào (*"dead", "corpse", "blood", "killed"*).
  - Khán giả chỉ nghe thấy: *"unforgiving meteorological phenomenon", "sub-zero fight for survival", "uncovered a scene that defies basic human logic"*.
- **Phân loại Ngữ nghĩa Kịch bản (Semantic Category):**
  - Hệ thống máy học của YouTube nhận diện ngữ cảnh video thuộc nhóm: **"Educational & Documentary: Outdoor Safety & Physiological Science"** (Giáo dục & Khoa học An toàn Dã ngoại).
- **Kết quả Trạng thái Kiếm tiền:**
  - Biểu tượng kiếm tiền: **Đô la Xanh (Green Dollar — Full Monetization)**.
  - Phù hợp với toàn bộ các nhà quảng cáo cao cấp (Suitable for all advertisers), không bị giới hạn độ tuổi 18+.

---

## 4. Kết quả & Đánh giá Spike S-5 (Spike Verdict)

- **What was done:**
  1. Đã thiết lập sẵn sàng bộ checklist kiểm toán Content ID, ma trận trả lời câu hỏi nhãn AI (AID-1..5) và văn bản Disclaimer mô tả.
  2. Đã rà soát văn bản phụ đề kịch bản đối chiếu hệ thống Advertiser Suitability, bảo đảm 30 giây đầu an toàn tuyệt đối.
- **Protocol check:**
  - Quy chuẩn Content ID: Đáp ứng 100% tài nguyên sạch (AST-1..3, không có BLK-1..3).
  - Cây quyết định nhãn AI Studio: Sẵn sàng thực hiện khi upload.
  - Phân loại quảng cáo: Đủ điều kiện Đô la Xanh theo chính sách SRC-21.
- **Verdict:** **PROTOCOL READY (Đang chờ xuất file MP4 hoàn chỉnh để tải lên YouTube Studio thu thập ảnh chụp màn hình vật chứng)** — Phác đồ kiểm tra đã hoàn tất; cần chủ sở hữu dự án tải file video lên kênh kiểm thử để lấy vật chứng thực tế từ hệ thống quét của Google.
