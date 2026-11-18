# Sổ Quyết định Nội bộ Video (Video Decision Log)

- **Video:** The Qianlong Emperor's Southern Tour Scrolls (`southern-tour-scrolls-2026`)
- **Ngách:** AMN-8 (Objects of Asia)
- **Ngày lập:** 2026-11-18

Tập hợp các quyết định sáng tạo, lựa chọn kỹ thuật và thỏa hiệp biên tập phát sinh trong quá trình sản xuất tập phim này.

---

## Danh mục Quyết định

| Mã Quyết định | Ngày | Khâu công việc | Vấn đề / Lựa chọn | Quyết định cuối cùng | Lý do & Đánh đổi (Trade-off) | Người quyết định |
| :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| `VD-01` | 2026-11-18 | Dựng `long/en` SC-4 | Cảnh kéo lùi ra toàn dải cuộn và thước đo 13,9 m | Giữ cảnh kéo lùi cũ; chỉ thiết kế lại cây thước (tấm `VA-47`, vạch mỗi mét, nhãn chữ có chân) | Owner: cảnh đúng, chỉ cần đẹp hơn; đánh đổi: thêm một tấm ảnh dựng bằng `ruler_overlay.py` | Owner |
| `VD-02` | 2026-11-18 | Dựng `long/en` SC-4 đến SC-7 | Bản đồ và quạt | Bản đồ chỉ hiện khi nói về đường đi (SC-6, bản đồ nhỏ ở chỗ cần); cảnh nói về người thì dùng tranh, không dùng bản đồ; bỏ hình quạt | Owner: có nhiều ảnh mà lặp bản đồ là thừa; đánh đổi: một số cảnh chỉ còn lia máy trên cuộn | Owner |
| `VD-03` | 2026-11-18 | Dựng `long/en` SC-24 | Ba cuộn (5:19 đến 5:30) | Một tấm xếp chồng ba hàng (`VA-48`: Khang Hy cuộn ba, Càn Long cuộn bốn và sáu) giữ nguyên trong cả cảnh, không cắt liên tục; ý "ba phần" thuộc 5:19, không ở 0:41 | Owner chỉ ra cảnh cắt liên tục; cắt lại ba đoạn ở lượt sau (thuyền, sân và cổng thành) | Owner |
| `VD-04` | 2026-11-18 | Dựng `long/en` SC-34 | Đoạn thưởng thức tranh | Chạy tự do (zoom đi đâu cũng được), nhưng mọi khung hình đều thấy đường đi của quân (bản đồ nhỏ) | Owner: "zoom đi đâu cũng được, nhưng mọi khung hình đều phải thấy con đường của quân đi" | Owner |
| `VD-05` | 2026-11-18 | Dựng `long/en` SC-33 | Khung kết | Giữ khung kết ở 7:51; chỉ bỏ SFX của khung kết (SFX-07) | Owner: bỏ âm thanh, không bỏ khung | Owner |
| `VD-06` | 2026-11-18 | Dựng `long/en` (cảnh Phụng Sơn) | Chữ tên trên hình | Bỏ các chữ tên chồng lên hình (FENG SHAN và các nhãn tương tự) | Owner: không cần chữ; đánh đổi: người xem không đọc tên trên hình, tên có trong lời đọc | Owner |
| `VD-07` | 2026-11-18 | Dựng `long/en` SC-7 | Cảnh về họa sĩ | Mở bằng chân dung (`VA-15`) và đoàn lọng, không bắt đầu lia từ giữa cuộn; bản đồ không hiện ở cảnh này | Owner: lia từ giữa cuộn không khớp lời | Owner |
| `VD-08` | 2026-11-18 | Dựng `long/en` (khoảng 4:17) | Cho thấy màu | Chia bốn ô, mỗi ô một cảnh để thấy màu (`VA-45`, `VA-46`) | Owner yêu cầu bốn khung; đánh đổi: ghép ảnh nhận màu theo `VA-01` bằng `colour_grid.py` | Owner |
| `VD-09` | 2026-11-18 | Dựng bản nháp | Cỡ ảnh và thẻ bảo tàng | Bản nháp 1664×936 giữ đủ thẻ bảo tàng, không cắt bớt trường; cờ `--trim-card` chỉ dùng khi muốn; bản cuối dựng `--quality final` | Owner: không cắt thông tin trên thẻ; đánh đổi: nháp chậm hơn bản nhỏ hơn | Owner |
| `VD-10` | 2026-11-18 | Dựng `long/en` (khoảng 1:54 và 7:54) | Chuyển sang chương mới | Hạ màn rồi mới từ từ mở sang chương, theo kiểu điện ảnh | Owner: "làm cho nó điện ảnh lên"; chưa ghi rõ số cảnh | Owner |
| `VD-11` | 2026-11-18 | Dựng `long/en` SC-25 (5:39, 5:51) | Camera quá hẹp, người quỳ bị cắt khỏi khung | Chọn phương án B: giữ rộng từ đầu, đèn rọi lần lượt cây dù, người áo xanh cùng nhóm áo vàng, rồi người quỳ | Owner chọn trong ba phương án (`Owner-Review/VP-010_proposals_SC-25_5m39-5m51.jpg`); đánh đổi: đầu cây dù hơi sát mép trên khung | Owner |
| `VD-12` | 2026-11-18 | Dựng `long/en` SC-27 (6:20) | Cận cây dù quá sát | Chọn phương án A: zoom xa, đèn rọi nhẹ (độ tối 0,4) vào cây dù | Owner chọn trong ba phương án (`Owner-Review/VP-010_proposals_SC-27_6m20.jpg`) | Owner |
| `VD-13` | 2026-11-18 | Dựng `long/en` SC-20 (4:23) | Bản đồ nhỏ đứng yên | Khung vàng đi theo camera (camera phụ trên VA-01 phản chiếu chuyển động trên VA-03) | Owner báo bản đồ nhỏ chạy sai; vị trí VA-03 trên VA-01 đo bằng đối chiếu ảnh | Owner |
| `VD-14` | 2026-11-18 | Dựng `long/en` SC-28 đến SC-31 (6:27 đến 7:41) | Đoạn nhảy qua nhiều ảnh (VA-03, VA-30, dải cuộn) | Một đường camera liền mạch trên cả dải cuộn (`VA-01`) cùng bản đồ nhỏ đi theo camera: tường thành và lọng, rồi tới Thái Sơn, kéo lùi ra toàn cuộn, lại tới lọng, lại tới Thái Sơn, trôi dọc đường đi, rồi kéo lùi ra toàn cuộn; mỗi cảnh bắt đầu đúng khung mà cảnh trước kết thúc | Owner: "không nhảy cảnh nữa, mà dùng mini map và zoom tới những cảnh đó, tui muốn trường đoạn này liền mạch"; đánh đổi: chỗ gần lọng chỉ zoom tới khoảng 1500 điểm ảnh bề ngang (ảnh toàn cuộn kém nét hơn ảnh chi tiết VA-03); giữa các cảnh vẫn có chuyển mờ 0,4 s của gói nhưng hai khung giống nhau nên không thấy | Owner |

*Các quyết định chung của dự án liên quan: D-136 (không ảnh núi Thái hiện đại), D-137 (giọng như bản ngắn), D-138 (nhạc 12 đến 26 dB), D-139 (câu chào kết), D-140 (khoảng nghỉ cảnh 1,6 s).*
