# AMN-11 S-1 — Kiểm thử kỹ thuật hoạt hình: deep copy và shallow copy (EPIC-008B)

| Field | Value |
| :--- | :--- |
| Version | 1.0 (2026-11-10) |
| Status | Xong phần thử Manim; chờ owner chọn công cụ (C7) |
| Inputs | [D-041](../../../Decisions/D-041_amn11-gate2-pass-to-derisk.md) (cho phép thử trước khi chọn), [D-042](../../../Decisions/D-042_amn11-first-topic-deep-vs-shallow-copy.md) (chủ đề), [Channel/README](../Channel/README.md) CH-4 |
| Kết quả | Bản dựng thử không tiếng: [S1_copy-spike-silent.mp4](S1/S1_copy-spike-silent.mp4) (37,7 giây, 1080×1920, 1,8 MB) |
| Next step | Owner chọn công cụ; rồi EPIC-008C (giọng), EPIC-008D video 1 |

## At a glance
| | |
| :--- | :--- |
| Kết luận | **Manim làm được loại hình AMN-11 cần** (đồ thị đối tượng, mũi tên tham chiếu, đổi trạng thái, khối code tô màu, chữ tiếng Việt), dựng nhanh, và tách được ba tầng như CH-4 yêu cầu. Đề xuất chọn Manim cho video thử |
| Đã đo | Cài đặt khoảng 2 phút (thư viện hệ thống libpango1.0-dev, libcairo2-dev, môi trường Python riêng); dựng 26,2 giây mô phỏng mất 9–19 giây máy; 11,5 giây khối code mất khoảng 8 giây; ba vòng sửa hình |
| Không đo | Giờ của owner (bằng 0 ở bước này; KPI-7 đo ở video thử); công cụ thứ hai (mở rộng công cụ dựng hiện có, Motion Canvas) không làm, chỉ ước tính; chưa ghép giọng và khớp dòng thời gian với lời đọc |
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
| Motion Canvas | Mạnh về hoạt hình code, nhưng là TypeScript, tách khỏi công cụ Python của dự án (ước tính) |

## 6. Đề xuất cho owner
Chọn Manim cho ba video thử của AMN-11 (một decision record khi owner duyệt). Việc tiếp theo: kiểm thử giọng (EPIC-008C), rồi video 1 deep copy và shallow copy có lời đọc, khớp dòng thời gian.
