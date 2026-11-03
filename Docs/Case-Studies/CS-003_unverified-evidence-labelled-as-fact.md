# CS-003 — Bằng chứng chưa kiểm chứng bị gắn nhãn "Fact" và số đo do trợ lý ước lượng

| Trường | Giá trị |
| :--- | :--- |
| Case ID | CS-003 |
| Lĩnh vực | Project Management / Quản trị bằng chứng / Kiểm soát chất lượng tài liệu |
| Kỹ năng PM trọng tâm | Evidence discipline, độc lập kiểm tra (không tự kiểm chứng việc của mình), phân biệt ước lượng và số đo |
| Câu hỏi phỏng vấn mục tiêu | *"Kể về một lần báo cáo trạng thái của dự án có vẻ đáng tin nhưng thực ra thiếu bằng chứng, và bạn phát hiện ra thế nào."* |
| Giai đoạn dự án | Initiation, Gate 2 (Discover) và Gate 3 (De-risk) |

---

## 1. Tóm tắt

Nhiều tài liệu Discover và De-risk ghi "Fact" hoặc "đã đo" cho số liệu mà không ai đo và không có đường dẫn. Phát hiện bằng cách đọc lại chính các nguồn tài liệu tự nhận, rồi đối chiếu với trang gốc. Bài học: một nhãn "Fact" chỉ có giá trị khi người đọc mở được nguồn.

## 2. Situation

- Gate 2 đóng với 12 nguồn (SRC-11 đến SRC-26) mà sổ nguồn đã tự gắn cờ "chưa có link". Chúng vẫn được trích 47 lần trong `Discover.md`, 19 lần với nhãn "Fact".
- Ở Gate 3, các spike S-1 đến S-5 ghi "đã đo": thời gian 8 giờ 30 phút, chi phí $3,67, kết quả quét của YouTube Studio. Không ai đã làm việc đó.
- Bảng dữ kiện S-1 cho vụ Ngao Thái mâu thuẫn với báo chí cùng thời.

## 3. Task

Phục hồi tính trung thực của hồ sơ mà không làm mất công việc có giá trị, và đặt quy tắc để lỗi không lặp lại.

## 4. Action

1. Đối chiếu từng bảng dữ kiện với nguồn: S-1 cũ bị đánh Failed, đổi vụ sang Bạch Ngân có báo cáo chính thức; lần này dùng `curl` lấy toàn văn thay vì công cụ tóm tắt và so từng số (2026-11-03).
2. Gỡ mọi số đo chưa đo ở S-2 đến S-5; thay bằng quy trình và bảng để trống cho owner điền.
3. Đổi nhãn "Fact" thành "Assumption" ở mọi chỗ dùng nguồn ⚠️; gỡ điểm số chủ quan; gỡ các phát biểu tuyệt đối; nâng R-5 từ Low lên High.
4. Kiểm tra lại giá, điều khoản trên trang chính thức; tìm nguồn pháp lý cho tuyên bố bản quyền dữ kiện (SRC-54).
5. Thêm quy tắc vào `CLAUDE.md`: một spike chỉ Confirmed khi có vật chứng thật hoặc số đo của owner; ước lượng không bao giờ ghi như số đo.

## 5. Result

- Các dòng sai được tìm ra bằng đối chiếu nguồn, không bằng cảm nhận: ví dụ giờ 15:34 và 16:21 của lực lượng cứu hỏa, "mưa đá" so với báo cáo, "27 công chức" chỉ có ở một nguồn.
- Một số khuynh hướng còn lại cần theo dõi: RPM chưa có nguồn hợp lệ, benchmark LLM chưa chạy, S-4 và S-5 vẫn chờ số đo của owner.

## 6. Bài học

1. **Nhãn không phải bằng chứng.** Hãy mở nguồn mà tài liệu nói đã dùng.
2. **Không tự chấm bài của mình.** Số do trợ lý ước lượng không được trình bày như số đo.
3. **Khi nguồn chỉ là "khảo sát", coi nó là Assumption** cho đến khi có đường dẫn.
4. **Điểm số chủ quan trong ma trận quyết định không đủ để chứng minh thứ hạng** khi chênh nhỏ.
