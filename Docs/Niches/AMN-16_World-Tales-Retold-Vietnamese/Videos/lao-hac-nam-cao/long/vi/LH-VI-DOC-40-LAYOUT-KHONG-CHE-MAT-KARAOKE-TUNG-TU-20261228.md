# LH-VI-DOC-40 — Layout không che mặt + karaoke từng từ (thay DOC-39)

Lỗi DOC-39/test 38: hộp karaoke 2 dòng dồn cục ở giữa trên, che mặt (SC03/SC08); badge lớn che mặt.

## Nguyên tắc cứng
1. **Mặt là vùng cấm tuyệt đối**: karaoke/inset/badge/header không giao hộp mặt nhân vật (mở rộng đệm 4% khung). Trước render: xác định hộp mặt từng cảnh; đặt lớp phủ vào vùng trống (trời/tường/sân), phía đối diện mặt chính.
2. **Karaoke từng từ, không dồn cục**: chia VO thành cụm 4–7 từ, **1 dòng duy nhất**; mỗi thời điểm chỉ 1 cụm; từ đang đọc vàng, còn lại trắng, nền đen mờ ôm sát chữ (không hộp to cố định). Cụm đổi theo timing thật từng từ; không hiện cả câu/2 dòng.
3. Karaoke dải trên y≈4,5% (ngang) / 5,5% (dọc), lệch trái/giữa/phải theo vùng trống từng cảnh (vd SC03 mặt trái → karaoke phải). Cỡ chữ ngang ≈3,2% rộng, dọc ≈3,2% rộng.
4. Inset ≤24% rộng ngang góc dưới đối diện mặt; dọc ≤39% rộng bên trái, đáy ≤73% cao, né cột nút TikTok phải + caption đáy. Badge ≤27% rộng góc dưới, không giữa khung che người.
5. Header nhỏ góc trái trên. Không chữ AI trên khung. Chuyển cảnh DOC-37 không đẩy mặt vào vùng karaoke/inset; zoom phải kiểm mặt cuối zoom vẫn ngoài vùng cấm, nếu không thì giảm zoom/đổi hướng lia.

## Mẫu đã dựng
SC01/SC03/SC08/SC06 ngang + dọc: karaoke 1 dòng 4–5 từ, 1 từ vàng; mặt Binh Tư/ông giáo/lão/bán cá/Cậu Vàng không bị che; inset/badge góc dưới.
