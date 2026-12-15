# Tệp sinh từ kịch bản: danh sách câu thoại, khung Publish-Pack, kế hoạch số tờ ảnh (bản nháp thiết kế)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 0.1, bản nháp (2026-12-15) |
| Trạng thái | **Chờ owner duyệt trước khi viết mã** ([EPIC-050D](../../../Tasks/epics/EPIC-050_video-process-fewer-approvals/incomplete/EPIC-050D_generate-voice-lines-publish-pack-image-plan.md) tiêu chí 2) |
| Căn cứ | [PRO-023](../../../Tasks/proposal/PRO-023.md) §4; [D-227](../../Decisions/D-227_accept-pro023-three-approval-points.md); [quy ước hình](../Images/README.md) §1b |
| Ví dụ đo | Kịch bản [S1 của video Aladdin](../../Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/S1_aladdin-hanna-diyab.md) |

## At a glance
| | |
| :--- | :--- |
| Vấn đề | Ba tệp (danh sách câu thoại, Publish-Pack, số tờ ảnh) đang viết tay từ cùng một kịch bản, nên lệch kịch bản và tốn công mỗi video |
| Đề xuất | Phương án A: sinh từ kịch bản như đang viết, không đổi mẫu kịch bản; trước hết là danh sách câu thoại và số tờ ảnh, khung Publish-Pack sau |
| Đã đo | Tách thử từ S1 §2 ra đúng 22 câu, 1.493 ký tự, trùng 22 trên 22 câu với bản viết tay |
| Cần owner | Duyệt phương án A (hoặc chọn B hay C) ở §5 |

## 1. Đầu vào có sẵn trong kịch bản
- S1 §2: mỗi cảnh `SC-n` có dòng `**Lời đọc:**`, câu cách nhau bằng dấu chấm, nghỉ ghi `[nghỉ ngắn]` hoặc `[nghỉ vừa]`.
- S1 §1: dữ kiện `F-n` kèm nguồn; §7: dòng đăng ký hình `VA-n` với nguồn và giấy phép; phần đầu: logline, độ dài, nguồn.
- Gói ngách: giới hạn chữ, quy tắc tiêu đề, cài đặt nền tảng cố định (bảng 1.4 và 2.2 của Publish-Pack lặp lại ở mọi video).

## 2. Ba tệp và phần nào sinh được
| Tệp | Sinh hoàn toàn từ kịch bản | Cần người hoặc trợ lý viết | Owner phải điền |
| :--- | :--- | :--- | :--- |
| Danh sách câu thoại | Mã `L-n`, cảnh, câu, số ký tự, tên tệp `voice/VA-nn_Ln.wav`, quãng nghỉ từ dấu `[nghỉ]` | không | tạo tệp giọng (việc chỉ owner làm) |
| Kế hoạch số tờ ảnh | Số giây (từ độ dài giọng hoặc số ký tự), số hình = giây ÷ 8, số hình AI = số hình trừ hình thật đã đăng ký, số tờ = số hình AI ÷ 8 làm tròn lên | cảnh nào lấy hình thật hay hình AI | tạo tờ ảnh |
| Khung Publish-Pack | bảng tệp cần lấy, bảng cài đặt cố định của từng nền tảng, bảng đối chiếu `F-n` với nguồn, dòng nguồn của bình luận | tiêu đề, mô tả, thẻ, câu hỏi bình luận | chọn kênh, đăng, báo số phút |

## 3. Ví dụ sinh thử từ S1 của Aladdin
Tách `**Lời đọc:**` của chín cảnh, bỏ dấu `*`, cắt ở `[nghỉ…]`, rồi cắt câu ở `.`, `?`, `!`:
- Ra **22 câu**, **1.493 ký tự**.
- So với [Voice-Lines](../../Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/aladdin-hanna-diyab-2026/Voice-Lines.md) viết tay: **trùng 22 trên 22** về cảnh và nội dung câu (so từng chuỗi, 0 khác biệt).
- Kế hoạch ảnh theo §2: 88,1 s ÷ 8 ≈ 11 hình; đã có 3 hình thật dùng (VA-02, VA-04, VA-05) nên cần 8 hình AI, tức 1 tờ (8 ÷ 8); đúng với số đã làm.
- Chưa thử: Publish-Pack (chưa có bản sinh thử), quãng nghỉ "nghỉ trước" (cột này viết tay có chữ "câu liền", "đầu cảnh", chưa suy ra được từ `[nghỉ]` khi đối chiếu).

Giới hạn của phép thử: chỉ một kịch bản, do cùng người viết cả mẫu lẫn bản đối chiếu; câu có dấu chấm trong số hay tên viết tắt chưa gặp.

## 4. Ba phương án
| Phương án | Làm gì | Lợi | Giá và rủi ro |
| :--- | :--- | :--- | :--- |
| **A. Sinh từ kịch bản như đang viết** | Một lệnh đọc S1 theo dạng hiện có, sinh Voice-Lines và bảng số tờ ảnh; có chế độ kiểm báo khi tệp viết tay lệch kịch bản; khung Publish-Pack làm sau khi A chạy ổn | Không đổi mẫu kịch bản, dùng được cho các kịch bản cũ; đã đo 22 trên 22 | Cắt câu dựa vào dấu câu: câu có dấu chấm trong tên viết tắt cần gõ thêm quy tắc; kịch bản viết lệch mẫu thì lệnh báo lỗi, không đoán |
| B. Thêm khối dữ liệu có cấu trúc vào mẫu kịch bản | Mỗi cảnh ghi sẵn danh sách câu, hình, chữ trên màn hình dạng bảng; lệnh chỉ đọc khối này | Chắc nhất, sinh được cả danh sách cảnh để so với hình (việc đang dở của 050A) | Đổi mẫu kịch bản và viết lại các kịch bản cũ; tốn công người viết mỗi video, ngược mục tiêu rút gọn |
| C. Không sinh, chỉ kiểm | Giữ viết tay, thêm lệnh so tệp viết tay với kịch bản và báo lệch | Rủi ro thấp, nhỏ nhất | Vẫn mất công viết tay; không giúp Publish-Pack hay số tờ ảnh |

## 5. Đề xuất và việc cần owner
**Khuyến nghị:** phương án A. Lý do: đã có một phép đo thật (22 trên 22), không đổi cách viết kịch bản, và kiểm được lệch. Khung Publish-Pack chỉ nên làm sau, khi hai tệp đầu chạy ổn trên video thứ hai.

**Owner quyết:** duyệt A, hoặc chọn B hay C. Sau khi duyệt, tôi viết mã theo [vidkit-code-rules](../../../.agents/rules/vidkit-code-rules.md) và đóng việc 050D bằng một bản hợp đồng đủ điều kiện; chưa viết mã trước khi owner duyệt.
