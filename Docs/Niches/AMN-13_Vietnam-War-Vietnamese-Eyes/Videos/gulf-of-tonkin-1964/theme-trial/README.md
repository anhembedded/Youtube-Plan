# Khung thử bản sắc AMN-13 (EPIC-013H)

Mười hai khung dựng bằng bộ công cụ vidkit từ `pack.json` thật của AMN-13 (khối `theme` và `fonts`, PRO-004, [D-112](../../../../../Decisions/D-112_amn13-approve-pro004-identity-many-sources.md)), ở 1920 × 1080 (`_16x9`) và 1080 × 1920 (`_9x16`). Đây là thiết kế để owner xem, chưa phải bằng chứng "đã duyệt". Nội dung chữ lấy từ nguồn đã có của video: [SRC-411 và SRC-412](../../../Sources.md), sơ đồ `VA-20`, nghiên cứu Hanyok, báo *Nhân Dân* 2004, VOV 2025. AMN-13 là video ngang; khung dọc chỉ để kiểm co giãn.

| Khung | Cái được thử | Lệch so với mẫu PRO-004 |
| :--- | :--- | :--- |
| `T1_info-card` | thẻ thông tin kiểu nhãn: tiêu đề, vạch kẻ, dòng đậm, dòng thường | vạch dọc màu nhấn bên trái; nhỏ hơn thẻ mẫu |
| `T2_source-tags` | bốn thẻ nguồn (lời kể, hồ sơ, ảnh, ngày nay) | nước nằm ngoài huy hiệu; chữ chi tiết không tô màu loại nguồn; chữ in hoa lệch dòng |
| `T3_dateline`, `T3b_dateline-over-photo` | dòng định vị, trên nền tối và trên ảnh tư liệu `VA-10` | chữ in hoa lệch dòng; bị cắt ở mép phải khung dọc |
| `T4_ruler-timeline` | thang thời gian kiểu thước, ba mốc | ghi chú cuối bị cắt; mốc tô màu nhấn; lệch trái |
| `T5_map-plate` | bản đồ vịnh Bắc Bộ, `border_policy` dashed (D-108) | biên giới nét liền; tiêu đề bị cắt; bản đồ tràn khung |

Chi tiết lệch và lỗi bộ công cụ: mục Resume của [EPIC-013H](../../../../../../Tasks/epics/EPIC-013_vidkit-niche-visual-identity/incomplete/EPIC-013H_amn13-pack-values-and-trial.md).
