# D-120 — AMN-13: bản đồ và thẻ trong video Vịnh Bắc Bộ dùng đồ họa của bộ công cụ theo bản sắc của ngách, bỏ hình tự thiết kế

**Scope:** video Vịnh Bắc Bộ 1964 của AMN-13 (`produce/VP-005_vi/scenes.json`); phần thay hình của [D-108](D-108_amn13-maps-borders-and-zoom-in.md) và [D-097](D-097_amn13-vietnamese-images-risk-accepted.md)
**Date:** 2026-11-15
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-15, sau khi xem bản so sánh hiện tại và đề xuất của năm đồ họa: *"cho phép tải PDF, làm mục 1, 3, 4, 5. à, cái bản đồ hình như có theme của vidket á, màu sáng thì phải, dùng nó đi, chứ ảnh bản đồ bản tải nhìn ko liên quan"* (SRC-420)

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích lời |
| 🟡 Assumption | điều chưa đo hay chưa kiểm |

## 1. Context
Owner chê đồ họa tự thiết kế trông giống máy làm. Trợ lý đề xuất năm thay đổi; owner chọn bốn (1, 3, 4, 5) và đổi hướng của bản đồ: thay vì ảnh bản đồ tư liệu tải về (`VA-21`), dùng tấm bản đồ sáng theo bản sắc của ngách mà bộ công cụ đã có (FX-08 kiểu tấm, EPIC-013F, giấy báo và mực của PRO-004).

## 2. Decision
🟢 1. **Thẻ chữ FX-07 thay bằng thẻ nguồn nhỏ FX-19** ở góc ảnh tư liệu (SC-4 và SC-5, năm thẻ): thẻ chỉ ghi loại và tên nguồn, lời nói vẫn do phụ đề.
2. 🟢 **Bỏ nền trơn `VA-09`:** ảnh của câu trước ở lại trên màn hình; chỗ sau đoạn phim thay bằng ảnh Tổng thống Johnson (`VA-16`) ở SC-4 và đoạn phim McNamara trước bản đồ (`VA-43`) ở SC-6.
3. 🟢 **Bản đồ `VA-60` đến `VA-62` và `VA-04a` thay bằng tấm bản đồ FX-08 của bộ công cụ** (bốn cấp: Đông Nam Á, Việt Nam, vịnh Bắc Bộ, Hòn Mê tới sông Gianh), đường biên giới nét đứt (`border_policy` dashed, D-108), cửa sổ không với tới Hoàng Sa và Trường Sa (bộ công cụ từ chối cửa sổ như vậy, D-022). Cấp cao đến thấp đi liền nhau theo lời nói. Tấm bản đồ chưa tự zoom được và đứng yên quá 7,5 giây thì bộ kiểm hình đứng yên từ chối (LINT-STILL); nên mỗi cấp được dựng bằng bộ công cụ thành ảnh 3840 × 2160 (`VA-63` đến `VA-66`) rồi đẩy chậm bằng FX-01 (owner: *"vậy bạn thêm zoom chậm chậm đi"*). Không nới ngưỡng của bộ kiểm.
4. 🟢 **Mục 2 (`VA-05b`):** thay hai dòng chữ tự gõ bằng trang thật của nghiên cứu Hanyok (NSA), tr. 208 ([SRC-421](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Sources.md)); tải bằng dòng lệnh bị máy chủ từ chối (403), owner tự tải và đặt tệp vào `Evidence/`; trang được cắt, không sửa nội dung.

## 3. Consequences
- `scenes.json`: các lớp FX-02 và FX-01 bản đồ thành FX-08; `cameras` c1 đến c4 của SC-1 bỏ; bản đồ `VA-60` đến `VA-62`, `VA-04a` và nền `VA-09` không còn dùng (tệp giữ trong `images/`).
- 🟡 Phụ đề chữ kem có viền tối nằm trên giấy sáng của tấm bản đồ: đọc được nhưng yếu hơn trên nền tối; owner xem rồi quyết (D-112 mục 2.4).
- 🟡 Tấm bản đồ ở khung ngang có bản đồ nhỏ bên trái và khoảng trống bên phải (bố cục của tấm bản đồ); chưa chỉnh `map_box`.
- Ảnh hưởng (mã): D-097, D-108, D-112, PB-11, SRC-420.
