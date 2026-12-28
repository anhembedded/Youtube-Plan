# LH-VI-DOC-147 — UI inset hợp bối cảnh Lão Hạc + trải nghiệm điện ảnh

Ngày: 2026-12-28. Trạng thái: mẫu chờ owner duyệt, chưa áp toàn tập, chưa đăng.

## Lỗi UI cũ cần bỏ
- Starburst vàng neon, sticky vàng, polaroid trắng, film strip, stamp hiện đại: chói, giống sticker mạng xã hội, lạc khỏi làng quê nghèo thời Nam Cao.
- Chữ sans đậm kiểu meme đè lên tranh sơn dầu làm vỡ không khí truyện.

## Hệ UI mới — chất liệu trong truyện
1. **Giấy dó + mực tàu** — mặc định: ký ức, lời kể ông giáo.
2. **Khung tre nứa buộc dây đay** — sân vườn, cổng, hàng rào.
3. **Chiếu cói viền vải nâu** — bữa cơm, sinh hoạt trong nhà.
4. **Lá chuối gói** — đồ ăn, gói bột đắng, sự nghèo/chắt chiu; đoạn bi dùng màu trầm, không hài.
5. **Mành tre / phên liếp** — trong nhà, nhìn qua khe cửa, chờ đợi.
6. **Bảng gỗ lớp học + phấn** — chỉ cảnh lớp học ông giáo/học trò.
7. **Quạt mo cau** — thay starburst cho câu đinh hài: vẫn bật, nhưng vàng mo tự nhiên, chữ mực nâu.
8. **Vải nâu vá chỉ** — đoạn bi, phần dành cho con, khăn gói; giảm hài sau SC50, cắt hẳn từ SC78.
9. **Sổ chỉ khâu của ông giáo** — hồi tưởng, ghi chép, sân vàng như mật.

Bảng màu khóa: nâu đất, vàng rơm nhạt, xanh lá chuối trầm, đỏ son gạch cua điểm nhỏ, mực nâu đen.
Cấm: vàng neon, trắng tinh polaroid, xanh/hồng hiện đại, viền đen dày kiểu sticker.
Chữ caption: serif, mực nâu (phấn trắng chỉ trên bảng gỗ), ngắn, đúng cụm thoại, không che mặt/Cậu Vàng.

## Tăng trải nghiệm điện ảnh
- **Chiều sâu 3 lớp:** cảnh nền đẩy máy chậm 1.00→1.055 smoothstep; inset vào 0.92→1.00 + trồi 26–30px; bóng đổ mềm lệch sáng. Inset như vật thật trong không gian, không dán phẳng.
- **Ánh sáng:** quét sáng ấm rất nhẹ một lần khi inset yên vị (0,3s), như nắng qua mành; đoạn bi tắt quét sáng.
- **Grade điện ảnh:** ấm nhẹ, tương phản vừa, vignette mềm; không làm tối mặt nhân vật.
- **Nhịp:** inset vào 0,8–1,2s vừa xem, giữ 1,4–2,8s đúng cụm thoại, mờ tắt trước câu đinh; chuyển cảnh 0,5–0,8s, bi 0,9–1,0s.
- **Mượt:** mọi chuyển động smoothstep chậm–nhanh–chậm trên ảnh gốc độ phân giải cao, 30fps, không crop nguyên pixel gây giật.
- **Âm thanh hình:** câu đinh hài quạt mo bật nhẹ kèm tiếng gõ mo/gỗ; đoạn bi chỉ giấy/vải mờ dần, chừa lặng sau câu.
- **Không dùng lung tung:** mỗi chất liệu gắn loại cảnh như bảng trên; một shot một inset, đặt vùng trống đối diện mặt.

## File mẫu
- `LH-VI-147-CONTACT-UI-INSET-BOI-CANH.jpg` — 9 mẫu trên cảnh thật HINH-51 + inset thật INSET-52.
- `LH-VI-GIF-147-INSET-DIEN-ANH-QUAT-MO.gif` — mẫu chuyển động điện ảnh SC05-1 thay starburst vàng.
- `cards/LH-VI-147-card-<style>.png` — 9 card trong suốt dùng lại khi dựng.
- `build147.py` — script dựng mẫu, sửa màu/chất liệu tại đây.

Bước tiếp: owner duyệt 9 chất liệu → áp vào video test 5p bản mới → duyệt rồi mới khóa toàn tập 312 shot.
