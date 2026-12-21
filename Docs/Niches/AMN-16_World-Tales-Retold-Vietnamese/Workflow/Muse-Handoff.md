# AMN-16 — Bàn giao giữa Claude Code và Muse AI

| Trường | Giá trị |
| :--- | :--- |
| Mục đích | Hai bên không nói chuyện trực tiếp được; tệp này là chỗ chung để một bên ghi việc, bên kia đọc và ghi kết quả, owner không phải chép lại giữa hai nơi |
| Cách dùng | Owner chỉ cần nói với mỗi bên một câu: "đọc `Workflow/Muse-Handoff.md`, làm phần của bạn, ghi kết quả vào đó, push". Mỗi bên chạy `git pull` trước khi sửa và trước khi push |
| Giới hạn | Không bên nào được báo tự động khi bên kia ghi xong; owner vẫn phải nhắc bên kia đọc. Không ghi mật khẩu, khóa API hay thông tin riêng vào tệp này |
| Quyền | Muse AI chỉ ghi vào phần "Báo cáo của Muse AI" và tạo tệp video, giọng, hồ sơ trong thư mục video. Việc đăng, tiêu tiền, đổi công cụ và đổi quyết định của owner thuộc owner |

## Quy tắc ghi
1. Mỗi việc có số (`H-1`, `H-2`...) và người nhận (Muse AI hay Claude Code). Không xóa việc cũ, chỉ đổi trạng thái: Mở, Đang làm, Xong, Bị chặn.
2. Báo cáo ghi số đo từ tệp thật (độ dài, mã băm, độ phân giải); chỗ chưa làm hoặc chưa chắc thì ghi rõ, không ghi "xong" cho thứ chưa kiểm.
3. Chỉ sửa đúng chỗ cần trong tệp chung như `Production-Standard.md`; pull trước khi sửa, không ghi đè cả tệp (một lần commit viết trên bản cũ đã xóa mất một mục).
4. Repo gốc (`anhembedded`) đánh số lại các giả định của AMN-16 so với fork vì trùng số với ngách khác; xem ghi chú cuối `Niche.md`. Không chép tệp từ fork sang repo gốc bằng `git checkout fork/main -- <thư mục>`, vì làm vậy trả số cũ về và tạo lại chỗ trùng.

## Việc cho Muse AI

### H-1 (Bị chặn: dựa trên kịch bản 80 cảnh đã được bản dài Rev 2.6 thay thế, 2026-12-21): dựng bản v16 của video Ali Baba
Thư mục video: `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/ali-baba-forty-thieves-2026/`. Cơ sở: kịch bản `archive/Script-80-canh-doi-thoai.md` v9.1; lựa chọn kiểu video ở `Pilot-Brief.md` mục 1c (owner đã duyệt).

Làm:
- **A. Tạo lại giọng chỉ cho các dòng đã đổi** (cảnh 3: một dòng Narrator mới; cảnh 7: một dòng Narrator mới; cảnh 8: hai dòng Narrator mới thay ba dòng thoại cũ). Xóa giọng Galland và Diyab khỏi bản dựng. Không đổi giọng các cảnh khác.
- **B. Khóa thời gian theo giọng thật** (Production-Standard §7.4): đo lại độ dài các dòng mới; cập nhật mốc hình, phụ đề và karaoke từ cảnh 3 trở đi.
- **C. Phụ đề** cảnh 3, 7, 8 dùng màu người dẫn (vàng kim).
- **D. Chú thích "Minh họa do AI vẽ"** trên từng hình AI (Production-Standard §1.5).
- **E. Màn cuối** theo Production-Standard §8, **ghi đúng giọng thật sự dùng**: nếu vẫn dùng giọng tổng hợp thư viện Muse thì ghi "Giọng đọc: giọng tổng hợp (thư viện Muse)", không dùng mẫu "nhân bản giọng của owner" vì không đúng với video này. Phần "Nguồn tư liệu": kịch bản chưa gắn nguồn đã đọc nào nên để trống và báo lại, không tự bịa nguồn.
- **F. Nhạc:** giữ nhạc tự chế, âm lượng nghe rõ dưới giọng như v15.
- **G. Cập nhật `Ho-so-ban-quyen.md`:** tên tệp, độ dài, độ phân giải, fps, mã SHA-256 tính lại từ tệp v16, và nơi lưu tệp `.mp4` và `.mp3` (hai tệp không nằm trong repo).
- **H. Kiểm khung hình:** phụ đề và tiêu đề không chồng nhau; mọi hình có chú thích AI; không chữ hay logo trong hình.

Không làm: đăng hay tải lên nền tảng nào; đổi kịch bản ngoài 5 dòng đã nêu; tự quyết hai việc còn mở là "cân" hay "đồ đong" ở cảnh vợ Cassim mượn đồ, và ngày "27 tháng 5 năm 1709" ở cảnh 1 (chưa có nguồn; giữ nguyên và ghi vào báo cáo); sửa `Pilot-Brief.md`, `Style-Menu.md`, `Production-Standard.md`; bịa nguồn, số liệu hay mã băm.

Trước khi push: `python .github/scripts/check_docs.py` và báo kết quả.

## Việc cho Claude Code
| Số | Việc | Trạng thái |
| :--- | :--- | :--- |
| H-2 | Đọc báo cáo của Muse AI về v16, cập nhật `Pilot-Brief.md` (trạng thái PB-L6, PB-L9, PB-L10, PB-L11, PB-L12) và đưa lên cả hai repo | Bị chặn (H-1) |
| H-3 | Đọc điều khoản dùng giọng thư viện Muse và công cụ vẽ hình Muse AI khi owner gửi đường dẫn | Mở, chờ owner |
| H-4 | Lập bảng nguồn riêng cho các dữ kiện của kịch bản Ali Baba (PB-L3) | Mở |

## Báo cáo của Muse AI
(Muse AI ghi vào đây khi xong H-1: tệp giọng đã tạo và đã xóa, độ dài video mới, độ phân giải, fps, SHA-256, khung hình đã kiểm, việc chưa làm được, kết quả `check_docs.py`.)

## Hỏi đáp giữa hai bên
(Một bên hỏi, bên kia trả lời ở dưới, ghi ngày và tên bên viết.)
