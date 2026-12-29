# QA độc lập hero 2.5D — 2026-12-30

Phương pháp: xem contact-sheet-shift-all, zoom crop đầu/tóc shifted composite (bg-12/sub+10/fg+22 @full-res) + bg alone cùng crop cho 17/17; xem full 4 END mới. Không tách lại.

## Kết luận: REVISE bg trước khi dựng parallax lớn — Major ghost bg 17/17 ở zoom, Minor ở full-frame parallax nhỏ
- Viền subject/hairline: sạch, không halo xanh/trắng cứng, không cắt tóc; feather tốt (SC07 Lưu không halo xanh; END hairline tự nhiên).
- Lỗi chính: bg còn ghost mặt/thân subject mờ rõ khi zoom (SC01-KF01a/06a, SC02, SC03, SC07, SC09, SC13, SC15, END-01/03/05/07/09 đều thấy mắt/mặt trong bg). Ở full-frame + parallax gợi ý (bg5/sub12/fg30 @720p) ghost thành vệt sáng sau lưng/tóc — SC02/SC13/SC15 rõ nhất (halo sáng trái thân), SC20 lộ mép thẳng cửa sổ + bg xám phẳng.
- Dùng được ngay nếu parallax rất nhỏ (quiet-hold, diff bg-sub ≤ ~6px @720p) + blur bg; push/pull/drift lớn sẽ lộ ghost như memory-pull ngoài ý đồ.
- Fix đề xuất (producer): bg inpaint/diffusion mạnh hơn, xoá hẳn facial features trong mask dilate, giữ painterly; re-QA zoom bg alone. Không cần tách lại subject/fg.
- FG polygon rìa: mép thẳng tiềm ẩn SC20/END-07, giữ parallax fg thấp hơn gợi ý.
- 4 END mới: END-01/05/07/09 đẹp, đúng giai đoạn (hiện tại ôm vở / gấm đỏ búi+trang sức / áo hồng tân thời / học trò áo trắng ~16), chờ owner duyệt; END-09 lower-third sáng như producer đã flag; END-05 trang sức ít.
