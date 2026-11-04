# CS-004 — Bỏ qua Gate 2 của ngách mới dưới áp lực "cần bằng chứng nhanh"

| Trường | Giá trị |
| :--- | :--- |
| Case ID | CS-004 |
| Lĩnh vực | Project Management / Quản trị gate / Thứ tự phase |
| Kỹ năng PM trọng tâm | Stage-gate discipline, phân biệt "làm nhanh trong một gate" với "bỏ gate", sửa cơ chế thay vì sửa triệu chứng |
| Câu hỏi phỏng vấn mục tiêu | *"Kể về một lần áp lực tiến độ khiến kế hoạch của bạn bỏ qua một bước kiểm soát, và bạn sửa quy trình thế nào để không lặp lại."* |
| Giai đoạn dự án | Initiation, Gate 2 (Discover) cho ngách mới |

---

## 1. Tóm tắt
Owner chọn hai ứng viên ngách (N2, TP-7) để làm video thử. Kế hoạch đề xuất "Discover gọn" rồi đi thẳng vào kịch bản, dựng video, tạo tài khoản và đăng, tức là việc của De-risk, bỏ qua Gate 2 của từng ngách. Owner phát hiện. Nguyên nhân không phải "quên", mà là ba cơ chế trong quy trình cho phép đường tắt; cả ba đã được sửa.

## 2. Situation
- Gate 2 và Gate 3 đã được duyệt ngày 2026-11-02 cho AMN-1. AMN-1 bị bỏ ngày 2026-11-03 (D-011), Discover mở lại.
- Ngày 2026-11-04 dự án đổi hướng sang kiểm chứng ngách bằng video ngắn để có bằng chứng nhanh (D-012). Khung [Chiến lược kiểm chứng](../Project-Management/Initiation-phase/Discover/Frameworks/Validation-Strategy.md) ra đời.
- Owner chọn N2 và TP-7 làm video thử (D-013).

## 3. Task
Tìm vì sao kế hoạch bỏ qua một gate, sửa cơ chế để mọi kế hoạch sau tự giữ đúng thứ tự, rồi mới làm tiếp Discover cho N2.

## 4. Action — phân tích nguyên nhân
| Nguyên nhân | Cơ chế | Sửa |
| :--- | :--- | :--- |
| Trạng thái gate là của cả dự án | Sổ phê duyệt ghi "Gate 2 passed" từ thời AMN-1; không có quy tắc nói gate tính riêng cho từng ngách, nên một ngách mới trông như đã ở sau Gate 2 | Approach §5 và khung quy trình: Gate 2 và Gate 3 tính riêng cho từng ngách; gate của ngách cũ không chuyển sang ngách mới |
| Khung mới có cửa tắt | Chiến lược kiểm chứng §2 chỉ đòi "qua lớp 0 của tiêu chí và có hồ sơ ngách"; vị trí của loạt thử trong các gate bị để `TODO → Plan phase` | Thêm §1a: bảng gate 2 đến 6 của chiến lược; điều kiện vào là qua Gate 2 của chính ngách |
| Áp lực tốc độ và mỏ neo | Mục tiêu "bằng chứng nhanh" và cụm "video thử" từ bước trước làm kế hoạch nhắm tới video thử, rồi nén Discover thành vài việc | Quy tắc: muốn nhanh thì làm gọn việc trong một gate, không bỏ gate; mọi kế hoạch bắt đầu bằng việc nêu gate hiện tại của dự án và của ngách |

Kiểm tra định kỳ thêm một dòng "thứ tự phase": kế hoạch đặt việc của gate sau trước khi gate hiện tại xong, hoặc ngách vào De-risk khi chưa có Gate 2 của nó, là lỗi.

## 5. Result
- Thứ tự sửa lại: Discover sâu N2 → owner duyệt Gate 2 của N2 → Discover sâu TP-7 → Gate 2 → De-risk cho ngách qua gate, cùng điều kiện.
- D-013 sửa thứ tự trong cùng ngày, trước khi làm việc nào; lựa chọn của owner không đổi.

## 6. Bài học
Một gate không được bỏ qua chỉ vì một quyết định đổi hướng (D-012) làm tốc độ thành ưu tiên. Khi một đơn vị công việc mới (một ngách mới) xuất hiện, trạng thái gate phải được đặt lại cho đơn vị đó.
