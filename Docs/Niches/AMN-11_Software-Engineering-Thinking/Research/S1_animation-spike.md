# AMN-11 S-1 — Kiểm thử kỹ thuật hoạt hình: deep copy và shallow copy (EPIC-008B)

| Field | Value |
| :--- | :--- |
| Version | 1.1 (2026-11-10): thêm demo Motion Canvas theo yêu cầu owner (SRC-267) · 1.0 (2026-11-10) |
| Status | Xong; owner chọn Manim ([D-043](../../../Decisions/D-043_amn11-manim-and-channel-before-first-video.md)) |
| Inputs | [D-041](../../../Decisions/D-041_amn11-gate2-pass-to-derisk.md) (cho phép thử trước khi chọn), [D-042](../../../Decisions/D-042_amn11-first-topic-deep-vs-shallow-copy.md) (chủ đề), [Channel/README](../Channel/README.md) CH-4 |
| Kết quả | Manim: [S1_copy-spike-silent.mp4](S1/S1_copy-spike-silent.mp4) (37,7 giây, 1080×1920, 1,8 MB). Motion Canvas: [S1_motion-canvas-demo-silent.mp4](S1/S1_motion-canvas-demo-silent.mp4) (14,6 giây, 0,4 MB, nhãn nhỏ gọi tên điểm mạnh ở từng bước) và ảnh trình chỉnh sửa [S1_motion-canvas-editor.jpg](S1/S1_motion-canvas-editor.jpg) |
| Next step | Owner chọn công cụ; rồi EPIC-008C (giọng), EPIC-008D video 1 |

## At a glance
| | |
| :--- | :--- |
| Kết luận | **Cả hai làm được loại hình AMN-11 cần.** Motion Canvas mạnh hơn rõ ở hoạt hình code (đổi từng token, tô sáng đúng vùng), ở hình tự cập nhật theo tín hiệu, và ở trình chỉnh sửa có dòng thời gian để khớp giọng; nhưng không có bản phát hành mới từ 14/12/2024 (SRC-266) và tách khỏi công cụ Python của dự án. Manim được bảo trì (bản 27/10/2026), cùng Python với mô hình. **Đề xuất: Manim cho loạt thử**; xét lại nếu video nặng về code là dạng thắng (§5a) |
| Đã đo | Cài đặt khoảng 2 phút (thư viện hệ thống libpango1.0-dev, libcairo2-dev, môi trường Python riêng); dựng 26,2 giây mô phỏng mất 9–19 giây máy; 11,5 giây khối code mất khoảng 8 giây; ba vòng sửa hình |
| Không đo | Giờ của owner (bằng 0 ở bước này; KPI-7 đo ở video thử); phương án mở rộng công cụ dựng hiện có chỉ ước tính; chưa ghép giọng và khớp dòng thời gian với lời đọc |
| Giới hạn | Thời gian của trợ lý không so được với giờ của một người dựng; số giây dựng phụ thuộc máy |

## 1. Đã kiểm khẳng định kỹ thuật (trước khi vẽ)
Chạy code ngày 2026-11-10 (Python 3.13.17, g++), mã nguồn ở `.agents/skills/produce-video/examples/amn11-copy-spike/facts.py` và `fd.cpp`:
- Shallow copy (`copy.copy`): hai đối tượng dùng chung một socket và một list; bản gốc `close()` thì `fileno()` của bản sao là −1.
- Deep copy (`copy.deepcopy`) của đối tượng giữ socket: `TypeError: cannot pickle 'socket' object`.
- C++, hàm sao chép mặc định của lớp giữ file descriptor: hai đối tượng cùng `fd=3`; khi hủy, `close(3)` trả 0 rồi −1 (đóng hai lần).

## 2. Hai nguyên mẫu
| Nguyên mẫu | Nội dung | Thời lượng |
| :--- | :--- | :--- |
| 1. Biến đổi code | Khối code Python; `copy.copy` đổi sang `copy.deepcopy`, kết quả thật hiện dưới mỗi dòng | 11,5 giây |
| 2. Mô phỏng có trạng thái | Đồ thị đối tượng qua năm bước: một đối tượng giữ socket; shallow copy dùng chung; đóng bản gốc làm bản sao mất kết nối; deep copy chép list nhưng báo lỗi ở socket; C++ đóng hai lần. Ranh giới "bộ nhớ chương trình" và "hệ điều hành, mạng". Kết: "Copy là chuyện ai sở hữu tài nguyên" | 26,2 giây |

Ba tầng (CH-4): `model.py` giữ mô hình kỹ thuật, thẻ mô hình và các bước (trạng thái đầy đủ của từng bước); `manim_scene.py`, `code_scene.py` chỉ vẽ. Đổi công cụ vẽ không phải viết lại mô hình.

## 3. Lỗi tìm ra và cách sửa (bài học cho video thật)
| Lỗi | Cách sửa |
| :--- | :--- |
| Chữ đổi bằng biến hình từng nét (morph) trông như rác giữa chừng | Đổi chữ bằng mờ dần (FadeTransform), không biến hình chữ |
| Khối code dựng bằng chữ thường mất thụt đầu dòng, dòng trống làm chồng dòng | Dùng khối code có sẵn của Manim (tô màu theo ngôn ngữ) |
| Ô đổi cấu trúc (thêm dấu gạch) biến hình lỗi | Ô đổi cấu trúc thì dựng lại, không biến hình |
| Câu dài bị thu nhỏ khó đọc trên điện thoại | Ngắt dòng, chữ tối thiểu tương đương 44 px |
| Câu kết đè chữ ranh giới | Ẩn mọi lớp nền trước câu kết |

Còn phải làm ở video thật: chữ trong khối code còn nhỏ (khoảng 28 px); khớp từng bước với lời đọc (dùng mốc thời gian từ phụ đề như AMN-8); kiểm vùng an toàn của giao diện nền tảng.

## 4. Chi phí lần đầu và chi phí biên (FIX-14)
- **Lần đầu:** cài đặt và bộ thành phần (ô, mũi tên, ranh giới, chú thích, khối code) dựng trong cùng buổi; ba vòng dựng và xem ảnh trích.
- **Biên:** nguyên mẫu 1 dùng lại kiểu chữ, màu, hàm co chữ của nguyên mẫu 2, thêm một cảnh mới chỉ cần mô tả nội dung; dựng lại một cảnh mất dưới 20 giây máy.
- Số đo cho owner (KPI-7) chỉ có ở video thử: phần hình do trợ lý làm, owner chỉ xem và duyệt.

## 5. So với phương án khác (ước tính, chưa thử)
| Phương án | Đánh giá |
| :--- | :--- |
| Manim (đã thử) | Có sẵn mũi tên, biến đổi, khối code, chữ Pango; dựng nhanh; giấy phép MIT (SRC-259); cần thư viện hệ thống khi cài |
| Mở rộng công cụ dựng hiện có (Pillow) | Phải tự viết mũi tên, nội suy chuyển động, tô màu code; hợp ảnh chụp như AMN-8 hơn là sơ đồ động (ước tính) |
| Motion Canvas | Đã thử, xem §5a |

## 5a. Demo Motion Canvas (thêm 2026-11-10, theo yêu cầu owner)
Cùng câu chuyện, dựng để phô điểm khác biệt (mã nguồn: `.agents/skills/produce-video/examples/amn11-copy-mc/` (đã gỡ khỏi kho ngày 2026-11-20, xem lịch sử Git)). Motion Canvas 3.17.2 (TypeScript, giấy phép MIT); dựng qua trình chỉnh sửa trong trình duyệt, tự động hóa bằng Playwright.

| Điểm khác biệt (số trên nhãn của demo) | Trong demo | Manim |
| :--- | :--- | :--- |
| ① Hình tự cập nhật: mũi tên là hàm của vị trí và độ mờ của đối tượng | `b` trượt vào, hai mũi tên tự đi theo; `b` mờ đi thì mũi tên mờ theo | Phải tự dựng lại mũi tên từng bước |
| ② ④ Code đổi từng token (`code.edit`, `insert`, `replace`) | Thêm dòng `a.sock.close()`; chỉ chữ `copy` thành `deepcopy` và dòng kết quả thay, phần còn lại đứng yên | Đổi cả dòng; biến hình chữ trông như rác (đã gặp ở §3) |
| ③ Một tín hiệu đổi trạng thái cả hệ | `open(false)`: socket, kết nối, mọi mũi tên cùng đỏ | Đổi màu từng đối tượng trong từng bước |
| ⑤ Tô sáng đúng vùng code (`selection`) | Dòng `TypeError` sáng, phần còn lại mờ | Phải tự làm |
| Trình chỉnh sửa có dòng thời gian, mốc thời gian có tên | Mốc `shallow`, `close`, `deep` kéo thả trên dòng thời gian để khớp giọng (ảnh chụp) | Không có; khớp giọng bằng mốc lấy từ phụ đề (cách đang dùng ở AMN-8) |
| Bố cục kiểu flexbox | Khối tiêu đề, code, chú thích tự xếp | Tự đặt toạ độ |

| Đo | Manim | Motion Canvas |
| :--- | :--- | :--- |
| Cài đặt | Khoảng 2 phút, cần thư viện hệ thống (pango, cairo) và môi trường Python riêng | 10 giây (npm), không cần thư viện hệ thống |
| Dựng | 9–19 giây máy cho 26 giây hình | Khoảng 10 giây cho 14,6 giây hình (qua trình duyệt tự động) |
| Vòng sửa | 3 | 3 (một lỗi biểu thức chính quy, một lỗi thứ tự sửa, một vòng chỉnh chữ) |
| Ngôn ngữ, chỗ của mô hình | Python, cùng `model.py` | TypeScript: mô hình phải viết lại bằng TypeScript hoặc xuất từ Python sang JSON |
| Bảo trì (SRC-266) | Bản 0.22.1 ngày 27/10/2026 | Bản 3.17.2 ngày 14/12/2024; không có bản mới gần 23 tháng |
| Xuất video không giao diện | Dòng lệnh | Cần trình duyệt mở trình chỉnh sửa (tự động hóa được, nhưng dễ vỡ khi giao diện đổi) |

## 6. Đề xuất cho owner
Chọn Manim cho ba video thử của AMN-11 (một decision record khi owner duyệt): cùng Python với mô hình, dựng bằng dòng lệnh, đang được bảo trì. Motion Canvas thắng rõ ở hoạt hình code và khớp giọng bằng dòng thời gian; nếu loạt thử cho thấy video nặng về code là dạng giữ người xem tốt nhất, xét lại (phương án ghép: Motion Canvas cho đoạn code, Manim cho mô phỏng, cùng một mô hình xuất JSON). Việc tiếp theo: kiểm thử giọng (EPIC-008C), rồi video 1 deep copy và shallow copy có lời đọc, khớp dòng thời gian.
