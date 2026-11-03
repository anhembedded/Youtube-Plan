# S-3 — Bản đồ 3D và hình minh họa AI cho video pilot (vụ Bạch Ngân 2021)

> **Phiên bản 2 (2026-11-02).** Bản 1 viết cho vụ Ngao Thái đã bỏ ([D-004](../../../../Decisions/D-004_choose-new-pilot-case.md)). Bản này thiết kế lại cho vụ được duyệt ở [D-005](../../../../Decisions/D-005_approve-baiyin-race-as-pilot.md), theo kịch bản [S-2 v2](S2_pilot-script-voice.md) và dữ kiện [S-1 v3](S1_baiyin-fact-freeze.md). Chưa có clip hay ảnh nào được tạo.

- **Linked risk:** R-2 (khiếu nại bản quyền), TR-07 (sa đà làm bản đồ hoàn hảo), TR-08 (ảnh AI thiếu nhất quán hoặc lệch sự thật), C3 (14 giờ/tuần)
- **Question:** Ba góc máy bản đồ dựng sẵn và một bộ prompt ảnh AI cố định có đủ minh họa kịch bản mà không bịa chi tiết ngoài dữ kiện, không dùng ảnh báo chí, và trong thời gian owner chịu được không?
- **Success rule:** 3 clip bản đồ có ghi nguồn dữ liệu đúng quy định (AST-1); bộ ảnh AI chỉ có cảnh rộng, bóng người nhỏ, không mặt, không máu, không chi tiết trái dữ kiện; thời gian làm là **số owner tự đo**.
- **Failure rule:** nếu owner làm clip bản đồ mất hơn mức C3 cho phép, hoặc ảnh AI cho ra mặt người hay chi tiết sai → khóa chặt 3 góc máy và chuyển toàn bộ ảnh sang cảnh rộng không người.
- **Timebox:** phần thiết kế trong buổi 2026-11-02; phần thực hiện chưa tính giờ vì cần owner.
- **Thuộc Task:** [EPIC-001C3](../../../../../Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C3_pilot-map-visual.md) | **Gate:** De-risk (Gate 3)

---

## 1. Ba góc máy bản đồ

> **Chi tiết từng clip (độ dài, tham số camera, toạ độ ước lượng, các bước làm, cách kiểm) nằm ở [Clip-Spec](Clip-Spec.md).** Bảng dưới đây là tóm tắt.

Chỉ dùng ba góc máy dựng sẵn để tránh bẫy sa đà chi tiết (TR-07). Độ cao địa hình lấy từ S-1 v3; **độ cao camera và toạ độ là tham số thiết kế, chưa thử trong Google Earth Studio**.

| Mã | Góc máy | Địa điểm và độ cao tham chiếu | Dùng ở | Tham số camera |
| :--- | :--- | :--- | :--- | :--- |
| CAM-1 | Bay xuống từ trên cao | Khu thắng cảnh Hoàng Hà Thạch Lâm, huyện Cảnh Thái (F-15) | Act 0, đầu Act 1 | Điểm khởi đầu tìm kiếm: thị trấn huyện Cảnh Thái khoảng 37,184°B 104,064°Đ (SRC-51); khu thắng cảnh nằm về phía đông nam. **Đã xác định vị trí (2026-11-02, SRC-52):** thôn Long Loan (Longwan), sát sông Hoàng Hà, khoảng 36,894°B 104,321°Đ (đổi từ Plus Code `V8VC+F78` trong ảnh chụp màn hình của owner); các nhãn trên bản đồ là Longwan Theater, Shilin Hotel và Panlong Cave. Độ cao và góc camera do owner đọc từ Earth Studio sau khi đặt |
| CAM-2 | Bám tuyến chạy | Từ điểm xuất phát (1.595 m) lên CP3 (2.230 m) rồi về đích (1.358 m) (F-18, F-19) | Act 1 | Bản đồ tuyến owner gửi (SRC-53, F-52): xuất phát và đích gần nhau ở góc đông nam; tuyến đi lên phía bắc dọc sông tới CP2, rồi CP3 và CP4 ở phía đông bắc, vòng sang phía tây qua CP5 đến CP9 rồi về. Bản đồ không có toạ độ, nên owner đối chiếu bằng mắt với địa hình trong Earth Studio (sông ở phía đông) và chỉ ghim các điểm nhìn khớp rõ |
| CAM-3 | Zoom đoạn CP2 đến CP4 | Đoạn 14 km, cao nhất 2.230 m, CP3 không có điểm tiếp tế (F-20) | Act 2, Act 3 | Đoạn CP2 đến CP3 (8,5 km theo F-52, F-53) là đoạn được tô đen "Accident" trên bản đồ: zoom vào đoạn này, từ bờ sông lên sườn cao. Vị trí các điểm chỉ lấy từ bản đồ SRC-53, chưa có toạ độ |

**Điều kiện dùng Earth Studio (Fact, SRC-28, kiểm tra 2026-11-02):** cần tài khoản Google, chỉ chạy trên trình duyệt Chrome, và phải **gửi biểu mẫu xin quyền truy cập, nhận email chấp nhận hoặc từ chối**. Thời gian duyệt chưa biết, đây là điểm có thể chặn khâu bản đồ; không có tài khoản được duyệt thì dùng phương án dự phòng: chụp màn hình Google Earth Pro có ghi nguồn, kiểm tra lại điều khoản trước. Tạo tài khoản là việc của owner.

**Nguồn dữ liệu bản đồ:** giữ nguyên logo Google và dòng ghi nguồn mặc định của Earth Studio ở góc màn hình, như quy định ở AST-1 ([Chính sách YouTube](../../../../Project-Management/Initiation-phase/Discover/Frameworks/YouTube-Policies-Compliance.md)). Điều kiện sử dụng hiện hành của Google Earth Studio là Fact cần kiểm tra lại trước khi xuất bản, `TODO → De-risk phase`.

**Độ phân giải:** 1920x1080, 30 fps, MP4. Đây là cấu hình đề xuất.

**Thời gian làm:** mục tiêu 45 phút cho cả ba clip là **mục tiêu**, chưa có số đo. Owner bấm giờ khi làm thật (EPIC-001C4).

---

## 2. Bộ ảnh minh họa AI

### 2.1 Quy tắc

- Chỉ cảnh rộng: bóng người nhỏ trên địa hình, không mặt, không cận người, không máu, không thi thể.
- Chỉ vẽ cái đã có trong dữ kiện: **mưa, gió mạnh, đồ mỏng (áo cộc, quần đùi), đá và vách khô nứt của khu thắng cảnh**. Không vẽ bão tuyết, tuyết, mưa đá hay sương mù: báo cáo không xác nhận (F-29) và S-1 v3 §3 cấm "mưa đá" như sự thật.
- Không ảnh báo chí, không ảnh thật của vụ việc, không logo hay biển hiệu có chữ.
- Công cụ tạo ảnh chưa được owner duyệt; các prompt dưới đây viết trung tính để dùng với công cụ nào được chọn.

### 2.2 Chuỗi tham số cố định

```text
wide cinematic documentary still, rugged arid canyon and stone pillars of northwest China, overcast sky, steady rain, strong wind, muted desaturated colours, 35mm lens, no text, no faces
```

### 2.3 Sáu cảnh

| Mã | Đoạn kịch bản | Cảnh (thêm vào chuỗi tham số) | Dữ kiện |
| :--- | :--- | :--- | :--- |
| SCN-01 | Act 0 | rộng, vạch xuất phát ngoài cổng khu thắng cảnh buổi sáng, hàng người nhỏ xa xa | F-15, F-25 |
| SCN-02 | Act 1 | tuyến chạy uốn lượn qua các trụ đá, bóng vài người chạy rất nhỏ | F-18 |
| SCN-03 | Act 2 | bóng người mặc đồ mỏng trên sườn dốc khi mưa bắt đầu | F-23, F-25 |
| SCN-04 | Act 2 | điểm kiểm soát trơ trọi giữa núi, lều nhỏ, hai bóng người, không bàn tiếp tế | F-20, F-48 |
| SCN-05 | Act 3 | đoàn người đèn pin lên dốc trong chiều tối, cảnh rộng | F-41 |
| SCN-06 | Act 3 | trực thăng quân sự trên thung lũng ở bình minh | F-43 |

Mỗi ảnh phải được owner xem và loại nếu có mặt người, chữ hoặc chi tiết trái dữ kiện trước khi dùng.

---

## 3. Phân thư mục tài nguyên

Timeline chỉ chứa tệp từ ba nguồn sạch: bản đồ Earth Studio (AST-1), ảnh AI (AST-2) và âm thanh/nhạc (AST-3), theo SAF-2 ([Chính sách YouTube §4](../../../../Project-Management/Initiation-phase/Discover/Frameworks/YouTube-Policies-Compliance.md)). Các thư mục chưa tồn tại và chưa có tệp nào; owner tạo khi làm thật.

---

## 4. Kết quả và đánh giá

- **Đã làm (bản giấy):** thiết kế ba góc máy và sáu cảnh, bám S-1 v3 và S-2 v2.
- **Đã có (owner, 2026-11-02):** đã xin được quyền dùng Earth Studio; đã dựng thử một clip "Test" bằng kết xuất trên đám mây (H.264 .mp4, xếp hàng rồi xong); file kết xuất **có logo Google** (theo lời owner). Chưa kiểm tra dòng ghi nguồn dữ liệu (Landsat/Copernicus...) có trong video không, và chưa ai kiểm tra clip này có đủ yêu cầu ghi nguồn của Google trong suốt thời lượng không.
- **Chưa có vật chứng:** ba clip chính thức, sáu ảnh, thời gian làm thật. Toạ độ và tham số camera còn `TODO`.
- **Rủi ro biết trước:** điều kiện sử dụng của Earth Studio và của công cụ tạo ảnh chưa kiểm tra lại; chưa chọn công cụ ảnh.
- **Verdict:** **BLUEPRINT READY.** Chỉ chuyển sang Confirmed khi owner tạo ba clip và sáu ảnh thật, bấm giờ và kiểm tra theo §2.1 (EPIC-001C4).
