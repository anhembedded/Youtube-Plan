# Bản mô tả hình vẽ tái hiện — video Aladdin và Hanna Diyab (AMN-16)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 0.1 (2026-12-15) |
| Trạng thái | Chờ owner tạo hình; chưa chọn công cụ vẽ ([D-226](../../../../Decisions/D-226_amn16-aladdin-video-ai-reenactment-images.md)) |
| Nối với | [S1](S1_aladdin-hanna-diyab.md) §2 và §7, [Pilot-Brief](Pilot-Brief.md) PB-1 và PB-3, [Aladdin-Source-Rights](../../Research/Aladdin-Source-Rights.md), `R-48`, `R-49` |

## 1. Vì sao cần
Owner xem bản dựng và thấy hình chưa phù hợp: thiếu hình người và cảnh truyện, cần chân thực, mới mẻ, hình phải liên quan nội dung. Kho mở của bảo tàng (Met, Cleveland, đọc 2026-12-15) chỉ có một ảnh Aleppo năm 1844; không có hình người hay cảnh Aleppo, Paris, Versailles đúng thời Diyab; hình Aladdin có được là bản in 1916 kiểu sách thiếu nhi, trái `PB-1` và làm tăng `R-48`.

## 2. Nguyên tắc
1. **Hình vẽ tái hiện chỉ minh họa, không phải tư liệu.** Mọi hình AI có chú thích trên màn hình "Minh họa do AI vẽ" (`PB-3`); ảnh thật giữ chú thích nguồn như cũ.
2. **Không vẽ mặt người thật.** Không có chân dung của Diyab nào được biết trong các nguồn đã đọc ([SRC-570](../../../../Evidence/SRC-570.txt)); nhân vật quay lưng, nghiêng hoặc trong bóng. Không dùng khuôn mặt của Galland hay Lucas.
3. **Không dấu hiệu thiếu nhi** (`PB-1`, `R-48`): không hoạt hình, không đèn thần, thần đèn, thảm bay, màu sặc sỡ; phong cách tranh sơn dầu tài liệu, màu trầm, ánh nến.
4. **Không viết chữ trong hình**, không logo, không vật hiện đại.
5. **Chi tiết trang phục và kiến trúc chỉ gần đúng**: chưa có nguồn đã đọc về trang phục người Maronite ở Aleppo năm 1709; ghi là Open question và không gọi là "đúng thời" trong lời đọc.
6. Khổ dọc 9:16, ít nhất 1080×1920; chừa khoảng trống phía dưới cho phụ đề và phía trên cho dòng nguồn.

## 3. Danh sách hình (8 hình AI, giữ 3 ảnh thật làm chứng cứ)
Câu lệnh viết bằng tiếng Anh, dùng được cho mọi công cụ. Dán thêm vào mọi câu lệnh phần **phong cách chung** ở §4.

| Mã | Cảnh | Hình | Câu lệnh |
| :--- | :--- | :--- | :--- |
| IL-1 | SC-1, SC-9 | Bàn học giả ban đêm, một bản thảo Ả Rập mở, đèn dầu thường, không có người | `A scholar's desk at night, an open Arabic manuscript with calligraphy, a plain brass oil lamp, warm candlelight, dark room, nobody in the scene, 1700s` |
| IL-2 | SC-2 | Galland ở bàn làm việc, nhìn từ sau lưng, giấy và sách chất đống | `A French scholar in 1700s clothing seen from behind, writing at a desk piled with books and loose pages, quill, candlelight, a Paris study` |
| IL-3 | SC-3 | Paris năm 1709: một thanh niên Levant mặc áo dài thắt đai đứng trước cửa nhà phố Paris, quay nghiêng, ngoài trời tối | `A young man from the Levant in a long robe with a sash, seen in profile at the door of a Paris townhouse, early evening, 1709, lanterns, cobblestones, two French gentlemen greeting him, faces in shadow` |
| IL-4 | SC-4 | Hai người ngồi bàn, một người kể bằng tay, một người ghi chép | `Two men at a small table in candlelight, one gesturing as he tells a story, the other writing in a notebook, faces in shadow, 1700s Paris interior` |
| IL-5 | SC-5 | Con đường từ Aleppo đến Paris: đoàn lạc đà, rồi cảng biển | `A caravan on a desert road at dusk heading toward a distant port with sailing ships, 1700s, wide landscape, small figures` |
| IL-6 | SC-6 | Cửa hiệu vải ở Aleppo, một thanh niên đứng ngoài ngưỡng cửa, người chủ quay lưng | `A cloth merchant's shop in an Aleppo market, bolts of fabric, a young man standing outside the doorway looking in, the owner turned away, warm dusty light, 1700s` |
| IL-7 | SC-6 | Phòng Gương Versailles, một người nhỏ bé ngẩng nhìn trần và gương | `The Hall of Mirrors at Versailles, a single small figure in Levantine dress looking up at the gilded ceiling and mirrors, chandeliers, vast scale, seen from behind` |
| IL-8 | SC-7 | Sân trong một nhà lớn ở Aleppo, đài nước, vòm đá, người ngồi một mình | `The stone courtyard of a large house in Aleppo with a fountain and arched iwan, one man sitting alone, late afternoon light, 1700s` |

Ảnh thật giữ lại: `VA-04` (Aleppo 1844, chú thích năm chụp), `VA-05` (bản thảo Ả Rập 1315, chú thích "không phải truyện Aladdin"), `VA-02` (trang tựa ấn bản Galland 1714, hình nhỏ ở SC-2). Bỏ đĩa Abbasid `VA-01` và trang tựa Lucas `VA-03` (trắng gắt, thấp phân giải).

## 4. Phong cách chung (dán vào cuối mọi câu lệnh)
```text
Documentary oil painting, realistic, muted earthy palette, low warm light, painterly texture, serious adult tone, no cartoon, no text, no logos, vertical 9:16
```

## 5. Owner làm gì
Câu lệnh dán sẵn cho công cụ ngoài: [Image-Prompts](Image-Prompts.md).
1. Chọn công cụ tạo ảnh bên ngoài (Claude Code không tạo được ảnh chân thực, đã vẽ thử bằng mã và loại) và xác nhận điều khoản dùng hình cho video đăng công khai ([D-226](../../../../Decisions/D-226_amn16-aladdin-video-ai-reenactment-images.md)).
2. Tạo 8 hình, nghe lại từng hình theo §2; hình nào có chữ, mặt rõ, hay trông thiếu nhi thì tạo lại.
3. Đặt tệp ở `images/` theo tên `IL-1.png` đến `IL-8.png`, báo công cụ và ngày tạo.
4. Tôi ghi từng hình vào [S1 §7](S1_aladdin-hanna-diyab.md), sửa timeline, dựng lại và xuất khung cho owner duyệt.
