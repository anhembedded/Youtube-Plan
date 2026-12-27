# LH-VI-DOC-39 — Layout video Lão Hạc ngang + dọc (bản xem trước duyệt)

Mã: LH-VI-DOC-39 | Ngày: 2026-12-28 | Trạng thái: CHỜ OWNER DUYỆT — chưa dựng lại video
Nguồn: hình LH-VI-HINH-34, inset/badge LH-VI-INSET-35, script LH-VI-SCRIPT-35, chuyển cảnh LH-VI-DOC-37
Lỗi bản test LH-VI-VIDEO-38 đã sửa trong thiết kế này: badge quá lớn che mặt → badge thu nhỏ, đặt góc dưới, không bao giờ vào vùng mặt/phụ đề.

## 1. Nguyên tắc chung (cả 2 hướng)
- Tranh chính full-frame, không viền, không nền mờ, không chữ "Minh họa do AI vẽ" trên khung (khai AI ở mô tả + credits cuối).
- Thứ tự lớp từ dưới lên: tranh chính → inset/badge → header → phụ đề karaoke. Phụ đề luôn trên cùng, không bị inset che.
- Mặt nhân vật chính là vùng cấm: inset/badge không che mặt, không che tay đang diễn, không che đạo cụ motif của cảnh.
- Inset đặt phía đối diện mặt nhân vật chính (mặt phải → inset trái; mặt trái → inset phải). Dọc luôn ưu tiên trái để né nút TikTok bên phải.
- Inset hiện đúng dòng thoại, tắt trước câu đinh (chống chia chú ý), trượt vào như ô truyện tranh (ngách 15), viền kem bo góc + bóng đổ nhẹ.
- Badge chỉ 2 chỗ SC01/SC06 (chữ trên dải giấy), còn lại là inset hình. Badge không phóng to làm tiêu đề.
- Chữ tiếng động/dấu cảm xúc (nếu có): chỉ nửa đầu hài, nhỏ, góc trên phía trống, tắt trước câu đinh, cắt hẳn từ SC78.

## 2. NGANG 1920×1080 (YouTube)
| Lớp | Vị trí | Kích thước tối đa | Ghi chú |
|---|---|---|---|
| Header "LÃO HẠC • NAM CAO" | Góc trái trên, lề 2,5% rộng / 2,2% cao | Chữ ~38px, nền đen mờ bo góc | Không che mặt; mặt sát trái trên thì ẩn header cảnh đó |
| Phụ đề karaoke | Vùng trên, dưới header, căn giữa, đỉnh hộp ở 8,5% cao | Hộp ≤92% rộng, chữ ~58px, tối đa 2 dòng, nền đen 70% bo góc, chữ trắng, từ đang đọc vàng | Không xuống đáy; câu dài tách 2 dòng, không thu chữ nhỏ hơn 48px |
| Inset | Góc dưới phía đối diện mặt, lề 2,5% rộng / 4,5% cao | ≤27% rộng (≤518px), tỉ lệ 4:3 | Viền kem 5px bo góc 18px; điện thoại xem ngang vẫn đọc được chi tiết |
| Badge | Góc dưới trái (hoặc phải nếu mặt trái) | ≤34% rộng (≤653px) | Dải giấy nguyên bản, không kéo giãn, không đặt giữa khung |
| Vùng cấm | 1/3 phía mặt nhân vật + dải phụ đề trên | — | Inset/badge không vào |

## 3. DỌC 1080×1920 (TikTok)
| Lớp | Vị trí | Kích thước tối đa | Ghi chú |
|---|---|---|---|
| Header | Góc trái trên, lề 2,5% / 1,5% cao | Chữ ~37px | Né nút tìm kiếm góc phải trên |
| Phụ đề karaoke | Vùng trên, đỉnh hộp ở 10,5% cao, căn giữa | Hộp ≤92% rộng, chữ ~50px, tối đa 3 dòng ngắn | Không che mặt nếu mặt ở giữa-trên: mặt sát trên thì đẩy hộp xuống tối đa 16% cao |
| Inset | Bên trái, đáy inset ở 73,5% cao | ≤40% rộng (≤432px), tỉ lệ 4:3 | Né cột nút phải (tim/bình luận/chia sẻ) và caption đáy |
| Badge | Căn giữa ngang, đáy ở 73,5% cao | ≤62% rộng (≤670px) | Trên vùng caption TikTok |
| Vùng cấm UI | Cột phải ~12% rộng từ 45% cao xuống; đáy 17% cao | — | Không đặt chữ/inset/badge vào |

## 4. Mở đầu / kết thúc / credits
- Giây đầu: hook nói ngay trên tranh SC01, không thẻ tiêu đề im lặng. Header hiện từ giây 0.
- Giới thiệu tác phẩm ở SC02 bằng thoại, không thêm thẻ chữ lớn che tranh.
- Credits cuối: thẻ tĩnh 2 cột (tác phẩm/tác giả, giọng tổng hợp từng vai, hình AI, kênh), nền giấy/tranh mờ, chữ đủ lớn đọc điện thoại, giữ ≥4 giây. Khai AI ở đây + mô tả.
- Short dọc: cùng layout dọc, CTA bản dài ở 3 giây cuối phía trên vùng caption (đáy ở 73,5% cao), không che mặt.

## 5. Chuyển cảnh theo layout (DOC-37)
- Phóng/lia máy không đẩy mặt vào vùng phụ đề/inset; điểm dừng cuối khung vẫn giữ mặt ngoài vùng cấm.
- Chia khung ghép hình: đường chia theo vật thật (nan rào, mép bàn), phụ đề vẫn vùng trên nguyên hộp.
- Slowmotion SC34/SC49: inset hòa về tranh chính, không thêm lớp chữ mới.

## 6. File xem trước kèm theo
- LH-VI-LAYOUT-39-CONTACT-NGANG.jpg — 4 khung ngang thật SC01 badge / SC03 inset / SC08 inset / SC06 badge
- LH-VI-LAYOUT-39-CONTACT-DOC.jpg — 4 khung dọc tương ứng
- LH-VI-LAYOUT-39-SODO-NGANG.jpg / SODO-DOC.jpg — sơ đồ vùng an toàn/vùng cấm
- LH-VI-LAYOUT-39-NGANG-1..4.jpg, DOC-1..4.jpg — từng khung riêng
- LH-VI-DOC-39-layout.json — tọa độ máy đọc cho vidkit

Chờ owner duyệt layout này → áp dựng lại video test, rồi toàn tập. Chưa đăng.
