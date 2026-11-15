# D-112 — AMN-13: duyệt PRO-004 (bản sắc "Nơi họ đứng: hồ sơ nhiều nguồn"), thay phần bảng màu của D-110, bỏ chi tiết bịa ở ảnh bìa

**Scope:** AMN-13 (`Where They Stood`); [PRO-004](../../Tasks/proposal/PRO-004.md); phần bản sắc hình ảnh của [D-110](D-110_amn13-visual-and-technical-pack-properties.md); các phần kỹ thuật khác của D-110 giữ nguyên
**Date:** 2026-11-15
**Status:** Accepted
**Decided by:** The owner, trả lời năm câu của PRO-004: *"Bản sắc "hồ sơ hai lời kể" có đúng chủ đề AMN-13 không? -> Có, nhưng chủ đề của ngách này rộng hơn mà. 2. OK. 3. ok. 4, chưa hiểu? theme design của ngách này bạn làm đúng chứ? phải làm cho nó ko giống AI nha. 5. bên đó đây rùi, nhưng bạn làm tiếp đi"* (chat, 2026-11-15). Dịch: 1. đúng, nhưng chủ đề rộng hơn; 2. đồng ý gắn nguồn bằng màu; 3. đồng ý bỏ chi tiết bịa và làm lại ảnh bìa; 4. chưa hiểu câu hỏi, và yêu cầu thiết kế theme của ngách này phải làm đúng và không giống AI; 5. phiên kia đã đẩy việc lên, nhưng trợ lý làm tiếp.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích lời |
| 🟡 Giải thích | câu 4 owner chưa hiểu; trợ lý giải thích, chưa quyết |

## 1. Context
D-110 (cùng ngày) chọn bảng màu "Đồng Chiến Trận": nền than tối `#0F1216`, nhấn vàng đồng `#D6A84E`. PRO-004 đánh giá hướng đó là diện mạo mặc định (nền tối, nhấn vàng) đổi màu, và đề xuất bản sắc "hồ sơ hai lời kể". Owner nói bản sắc đúng nhưng chủ đề ngách rộng hơn một vụ việc có hai lời kể.

## 2. Decision
🟢 1. **Duyệt hướng PRO-004, mở rộng:** bản sắc là **"Nơi họ đứng: hồ sơ nhiều nguồn"**: mỗi chuyện bắt đầu từ một nơi và một người; **màu gắn với loại nguồn** (lời kể, hồ sơ, ảnh, ngày nay), nước xuất xứ ghi bằng chữ trên thẻ, để dùng cho mọi đề tài của chiến tranh Việt Nam, không chỉ chỗ hai bên kể khác nhau. Thẻ "hai lời kể" chỉ là một trong sáu loại thẻ ([C4](../../Tasks/proposal/PRO-004_assets/C4_card-family.jpg)).
2. 🟢 **Gắn nguồn bằng màu:** đồng ý, và đổi nghĩa màu từ "theo bên" sang "theo loại nguồn" vì bên không đủ rộng (báo *Nhân Dân* khớp với hồ sơ Mỹ ở số thương vong tàu T-339).
3. 🟢 **Bỏ ba chi tiết bịa** (dấu "DECLASSIFIED", nhãn phim, tọa độ) và làm lại ảnh bìa: đã làm ([Art/banner-2560x1440.jpg](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Art/banner-2560x1440.jpg)); ba kiểu ảnh bìa cũ đã xóa.
4. 🟢 **Thay phần bản sắc của D-110:** bảng màu nền than và nhấn vàng đồng của D-110 mục 2.1 bị thay bằng bản sắc ở mục 1 khi bộ công cụ vẽ được; **giữ** các mục còn lại của D-110 (cỡ phụ đề 34, sàn đứng hình 7,5 giây, nhịp ngắt giọng, mức âm). Cho tới khi bộ công cụ hỗ trợ, các giá trị màu trong `pack.json` giữ nguyên để phụ đề trắng vẫn đọc được trên ảnh.
5. 🟡 **Câu 4 (dùng chung đợt việc ở bộ công cụ với PRO-003):** owner chưa hiểu. Giải thích: mã mới của bộ công cụ (thuộc tính diện mạo, thẻ phẳng, kiểu bản đồ, thang thời gian) viết **một lần**; mỗi ngách chỉ điền giá trị riêng của mình trong `pack.json` của ngách. Không phải viết hai lần. Chưa quyết, chờ owner xác nhận; không chặn việc thiết kế.
6. 🟢 Trợ lý làm tiếp phần thiết kế theme của AMN-13, với yêu cầu **không giống AI**: giấy phẳng, nét mảnh, chữ có chân, không phát sáng, không con dấu hay nhãn bịa.

## 3. Consequences
- PRO-004 chuyển Accepted (trừ câu 4). Việc còn lại của AMN-13 ở bộ công cụ nằm trong epic chung với PRO-003 (chưa lập).
- `Channel/Identity-and-Profile.md` mục 2.2 viết lại; còn lại ở hồ sơ kênh: quân hiệu tưởng tượng `WTS` ở ảnh đại diện phương án B và ở dấu mờ góc video (quân hiệu bịa); đề nghị thay bằng chữ đơn giản khi owner duyệt.
- Ảnh hưởng (mã): R-14, D-095, D-097, D-110.
