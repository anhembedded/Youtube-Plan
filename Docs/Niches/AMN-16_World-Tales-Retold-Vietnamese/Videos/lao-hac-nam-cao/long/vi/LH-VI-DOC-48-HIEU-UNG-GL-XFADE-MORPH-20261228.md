# LH-VI-DOC-48 — THIẾT KẾ HIỆU ỨNG GL-TRANSITIONS + XFADE-EASING + MORPH (2026-12-28)

> Mã LH-VI-DOC-48, kèm LH-VI-SCRIPT-48. Chờ owner duyệt; chưa dựng video, chưa đăng, chưa push.
> Owner xác nhận hướng hiệu ứng (GIF-47) và yêu cầu thêm biến hóa + tìm repo.

## Repo tham khảo
- gl-transitions/gl-transitions: kho tên hiệu ứng (Puzzle, BookFlip, CrossZoom, CircleOpen, DirectionalWipe, Morph, Ripple, Wind, WindowSlice); license riêng từng hiệu ứng, kiểm trước khi dùng code.
- scriptituk/xfade-easing: easing cubic-bezier + pagecurl cho FFmpeg xfade.
- FFmpeg xfade sẵn: renderer chính vidkit.
- PowerPoint Morph: trạng thái đầu→cuối cho inset/slowmotion.
- editly/remotion-transitions: tham khảo timeline/panel, không thay vidkit. RIFE/minterpolate: không dùng ảnh tĩnh.

## Biến hóa đã áp trong script 48
- 94/94 cảnh có dòng hiệu ứng 48 riêng: hiệu ứng DOC-37 + thời lượng + easing + biến thể gl/xfade luân phiên theo loại + Morph inset 2 trạng thái + Ken Burns Morph.
- Đếm biến thể theo loại: {'đứng hình phản ứng': 19, 'phóng/thu chậm': 15, 'mờ dần': 23, 'mờ chồng': 21, 'ô truyện trượt vào': 12, 'lia máy chậm': 25, 'cắt khớp hình': 15, 'tối dần': 11, 'lia máy nhanh': 2, 'chia khung ghép hình': 2, 'lật trang': 3, 'khép/mở vòng tròn': 5, 'hòa hình': 6, 'slowmotion': 2}
- Slowmotion đúng SC34/SC49; hiệu ứng vui cắt từ SC78; inset giữ 1,4–2,8s đúng dòng, tắt trước câu đinh; không che mặt/Cậu Vàng/sub.
- File máy đọc: LH-VI-DOC-48-hieu-ung-cues.json (94 cảnh).
- Bước tiếp: owner duyệt → GIF/video test SC01–08 với 4 hiệu ứng mẫu ghép hình/lật trang/inset Morph/slowmotion SC49 → duyệt mới áp toàn tập.
