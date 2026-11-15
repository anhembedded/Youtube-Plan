# D-110 — AMN-13: Phê duyệt hệ thống thuộc tính pack.json & phong cách thị giác Đồng Chiến Trận (Weathered Military Brass)

**Scope:** AMN-13 (`Where They Stood: Vietnam War`); toàn bộ video 16:9 ngang và Shorts vệ tinh của kênh
**Date:** 2026-11-15
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-15: *"Duyện thêo đề xuất, làm đi bạn, đảm bảo là `skill` nhận thức được nhé"*

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner duyệt đề xuất; chấm dứt dùng chung cấu hình AMN-8 |
| 🟡 Parameter note | các số đo đã được kiểm nghiệm qua mô phỏng khung hình 1920×1080 |

## 1. Context
Trước quyết định này, `pack.json` của AMN-13 được sao chép tạm từ AMN-8 (kênh cổ vật bảo tàng dạng video dọc). Cấu hình cũ mang bảng màu vàng kim hoàng gia `#DEB45A`, phụ đề 40px quá to che khuất bản đồ tác chiến, sàn đứng hình 6.0s và nhịp ngắt giọng dồn dập (0.45s) chỉ phù hợp cho video ngắn lướt nhanh, không tương thích với phim tài liệu chiến tranh giải mật dài 16:9 (`D-088`, `D-096`, `D-098`).

## 2. Decision
🟢 Phê duyệt áp dụng **Phương án A: Đồng Chiến Trận (Weathered Military Brass)** cho AMN-13:
1. **Bản sắc thị giác (`theme`):**
   - Nền khung hình (`background`): Than vi phim hồ sơ lưu trữ `(15, 18, 22)` `#0F1216`, khử độ chói khi xem màn hình lớn, hòa nhập hoàn hảo với ảnh tư liệu đen trắng.
   - Chữ thuyết minh & phụ đề (`text`): Trắng ngà cổ kính `(242, 239, 230)` `#F2EFE6`.
   - Màu điểm nhấn (`accent`): Vàng đồng huân chương & la bàn tác chiến `(214, 168, 78)` `#D6A84E` cho chữ karaoke và nhãn tài liệu.
   - Viền đổ bóng (`stroke`): Đen sâu `(12, 14, 18)` `#0C0E12`.
   - Tọa độ: `reference_width: 1920`, `reference_height: 1080`, `title_y: 260`, `source_y: 56`, safe zone `150`–`1770`.
2. **Quy chuẩn phụ đề (`subtitles`):**
   - Cỡ chữ `size: 34` (chuẩn phim tài liệu điện ảnh 1080p, trang nhã, không lấn át hiện vật/bản đồ).
   - Vị trí `bottom: 0.89` (tránh thanh điều khiển YouTube); `max_chars: 68` (tối ưu hóa ngữ nghĩa cho màn hình rộng).
3. **Kiểm soát khung hình & tư liệu (`lint`):**
   - `still_seconds: 7.5s` (cho phép giữ ảnh tĩnh/hải đồ lâu hơn để người xem đọc tọa độ và chi tiết).
   - `luma_floor: 18.0` (chấp nhận các cảnh chiến sự đêm, phòng radar).
   - `source_line: true`, `text_overlap: true`.
4. **Nhịp thở giọng đọc & ngắt nghỉ điện ảnh (`voice` & `pacing`):**
   - Khoảng nghỉ câu: `sentence_gap: 0.55s`, `scene_gap: 1.15s`, `before_last: 1.40s`.
   - `pacing.longest_speech: 28.0s`, `pacing.run_break: 0.90s` (hỗ trợ câu văn tài liệu phức hợp, giàu kịch tính D-098).
5. **Âm thanh & Chuyển cảnh:**
   - Nhạc nền và tạp âm chiến trường chìm sâu dưới giọng: `bed_below_db: [24.0, 28.0]`.
   - Hiệu ứng chuyển cảnh: `FX-11` (0.6s) tan biến tài liệu lịch sử mượt mà.

## 3. Consequences
- `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/pack.json` được cập nhật toàn diện và vượt qua 100% kiểm tra của `JsonNichePackLoader`.
- Khởi tạo [Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Editorial-and-Trust.md](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Editorial-and-Trust.md) ghi nhận các chuẩn `CH-6` đến `CH-12` của kênh.
- Các quy trình trong `.agents/skills/` (`produce-video`, `documentary-script-review`, `review-video`, `edit-narration`, `use-vidkit`) nhận diện và áp dụng linh hoạt bộ quy chuẩn riêng của từng ngách thay vì mặc định AMN-8.
