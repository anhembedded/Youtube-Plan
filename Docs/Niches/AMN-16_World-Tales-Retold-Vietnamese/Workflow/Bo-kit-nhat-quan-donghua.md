# BỘ KIT NHẤT QUÁN DONGHUA — CHỐNG THAY ĐỔI NHÂN VẬT/CẢNH

> Bộ công cụ sản xuất theo cách nhà sáng tạo donghua dùng Muse: khóa nhân vật bằng thẻ + bảng tham chiếu, khóa cảnh bằng khung đầu–khung cuối, tạo cảnh song song theo lô, QC khuôn mặt từng cảnh, ghép mượt. Đi kèm `Rule-nhat-quan-donghua-3D.md` (rule ràng buộc) — file này là **mẫu điền + quy trình thao tác**.
> Chuẩn đã duyệt: 5 cảnh Ali Baba ghép mượt (cắt khựng đầu 0,8–2s, hòa cảnh 0,35s, nhân vật nhất quán).

## 0. Nguyên tắc vận hành (đọc trước mỗi tập)

1. **Khóa trước, tạo sau.** Chưa duyệt thẻ nhân vật + bảng tham chiếu + thẻ bối cảnh thì không tạo cảnh nào.
2. **Nguyên văn, không diễn đạt lại.** Mọi prompt cảnh dán nguyên văn khối `CHARACTER LOCK` + `SCENE LOCK`; chỉ thay khối `ACTION` và `CAMERA`. Viết lại bằng lời khác = trôi mặt.
3. **Một cảnh = một hành động = một clip.** Hành động phức tạp tách thành 2 cảnh nối khung.
4. **Khung cuối cảnh trước = khung đầu cảnh sau** (cùng địa điểm/thời gian). Đây là khóa nối cảnh mạnh nhất.
5. **Lệch là tạo lại cảnh đó**, không vá bằng cắt khung/phụ đề/che mặt.
6. **Song song theo lô, QC theo lô.** Tạo nhiều cảnh cùng lúc, QC từng lô trước khi ghép; không chờ tuần tự từng cảnh.

## 1. Mẫu thẻ nhân vật (Character Card) — điền 1 lần/tập, dùng xuyên loạt

```text
CHARACTER LOCK — [TÊN NHÂN VẬT] (không sửa sau khi duyệt)
- Face: [hình dáng mặt, mắt, mày, mũi, môi, tuổi biểu kiến, màu da, dấu đặc biệt]
- Hair/beard: [kiểu, độ dài, màu, ngôi; râu: kiểu/độ rậm/màu]
- Body: [chiều cao tương đối, dáng, độ tuổi cơ thể]
- Costume: [áo/quần/giày: kiểu + màu + chất liệu + hoa văn; lớp trong/ngoài]
- Accessories: [từng món + vị trí đeo cố định + tay cầm]
- Identity colors: [2–3 màu nhận diện]
- Neutral expression: [mô tả gương mặt trung tính chuẩn đối chiếu]
- Forbidden: no face change, no age change, no hairstyle/beard change,
  no costume change, no added/removed accessories, no duplicate face
  with other characters, no extra fingers/limbs, no distorted face in turns.
```

Ví dụ đã duyệt (Ali Baba): mặt nam trưởng thành, tóc đen, râu ngắn; áo be, gi-lê nâu, dây thừng chéo ngực; ba con lừa chở củi là đạo cụ cố định đi kèm.

**Thẻ phụ cho nhân vật phụ/quần chúng:** ghi rõ “khác khuôn mặt nhân vật chính”, số lượng cố định từng cảnh, trang phục đồng phục theo nhóm (ví dụ: bốn mươi tên cướp — khăn đen, áo tối, không ai trùng mặt Ali Baba/Cassim).

## 2. Bảng tham chiếu nhiều góc (Reference Sheet)

Tạo **trước** cảnh đầu tiên, chủ kênh duyệt, lưu cùng hồ sơ tập:

| Tấm | Nội dung bắt buộc |
|---|---|
| Mặt | Chính diện, 3/4 trái, 3/4 phải, nghiêng; biểu cảm trung tính + vui/sợ/giận (cùng một cấu trúc mặt) |
| Toàn thân | Trước, sau, 3/4; thấy rõ trang phục + phụ kiện + vị trí đeo |
| Cận chi tiết | Trang phục, phụ kiện kể chuyện (đèn, nhẫn, bao vàng…), bàn tay cầm đạo cụ |
| Bối cảnh chính | Toàn cảnh từng địa điểm, góc máy sẽ dùng, đạo cụ cố định, bảng màu + hướng sáng |
| Nhóm nhân vật | Ảnh đứng cạnh nhau chốt tỉ lệ chiều cao + chống trùng mặt |

Quy tắc dùng: mọi lần tạo cảnh đính kèm tấm tham chiếu tương ứng (mặt khi cận, toàn thân khi toàn cảnh, bối cảnh khi đổi địa điểm). Đổi tạo hình = duyệt lại bảng + tạo lại cảnh đã làm.

## 3. Mẫu prompt cảnh (khóa mô tả nguyên văn)

```text
[CHARACTER LOCK nguyên văn của mọi nhân vật trong cảnh]
[SCENE LOCK: địa điểm, bố cục, đạo cụ cố định + số lượng, bảng màu,
 thời điểm, hướng/màu ánh sáng, thời tiết — nguyên văn theo thẻ bối cảnh]
ACTION: [một hành động chính: bắt đầu → diễn → tư thế kết nối cảnh sau]
CAMERA: [một chuyển động: đẩy vào / lia / theo nhân vật; khổ ngang 16:9]
STYLE LOCK: 3D donghua semi-realistic, cinematic light, consistent
 character design, no text, no logo, no watermark, no subtitle.
START FRAME: [mô tả/ảnh khung đầu]  END FRAME: [tư thế kết thúc]
```

- Chỉ sửa `ACTION` + `CAMERA` giữa các cảnh cùng nhân vật/địa điểm.
- Biểu cảm cảnh ghi trong `ACTION` (cơ mặt biến đổi, cấu trúc mặt giữ nguyên).
- Ghi hồ sơ từng cảnh: prompt nguyên văn, tham chiếu đã đính, số lần tạo lại, điểm cắt khựng.

## 4. Khung đầu – khung cuối nối cảnh (First/Last Frame)

1. Cảnh nối tiếp cùng địa điểm: trích **khung cuối đã QC đạt** của cảnh trước làm khung đầu cảnh sau; tư thế, hướng nhìn, vị trí đạo cụ, ánh sáng khớp tuyệt đối.
2. Cảnh mới địa điểm: tạo ảnh khung đầu từ bảng tham chiếu bối cảnh, duyệt rồi mới tạo chuyển động.
3. Tư thế kết thúc mỗi cảnh phải “nối được”: không kết thúc giữa cú quay mặt nhanh/mắt nhắm/tay che mặt.
4. Hướng di chuyển liên tục: đi trái→phải thì cảnh sau giữ hướng, trừ khi có nhịp quay đầu rõ trong hành động.
5. Điểm nối QC riêng: xem tốc độ thật + tua chậm, không đóng băng ≥0,4s, không đảo hướng, bóng chồng hòa cảnh không quá mức.

## 5. Quy trình tạo cảnh song song theo lô

| Bước | Việc | Đầu ra/Kiểm tra |
|---|---|---|
| 1 | Chốt kịch bản cảnh (56–72 cảnh dài), thẻ nhân vật, bảng tham chiếu, thẻ bối cảnh | Chủ kênh duyệt tạo hình |
| 2 | Chia lô 5–8 cảnh cùng địa điểm/nhân vật; viết prompt theo mẫu mục 3 | Bảng cảnh + prompt nguyên văn |
| 3 | Tạo song song cả lô (nhiều cảnh cùng lúc, không tuần tự) | Clip thô từng cảnh |
| 4 | QC lô: checklist mục 6; cảnh lệch tạo lại ngay trong lô | Lô đạt 100% mới sang lô sau |
| 5 | Cắt khựng/biến dạng 0,8–2s đầu mỗi clip; trích khung cuối làm khung đầu lô/cảnh kế | Clip sạch + khung nối |
| 6 | Ghép thử đoạn (test thấp): hòa cảnh 0,35s + hòa âm, hoặc cắt cứng đúng nhịp | Xem nối tốc độ thật |
| 7 | Gắn giọng ghim + thẻ diễn xuất, phụ đề karaoke, nhạc gốc 10–15%, watermark trôi, chữ chạy | Bản test đầy đủ |
| 8 | Chủ kênh duyệt test → dựng final Full HD 30fps, QC khung nét 100% | Final + hồ sơ + SHA-256 |

Lưu ý thời gian thật: 1 cảnh donghua ~8s từng mất ~12 phút khi làm tuần tự + kiểm tra; song song theo lô rút ngắn rõ rệt (5 cảnh mẫu làm trong vài phút ở khâu tạo), nhưng vẫn phải tính cảnh hỏng tạo lại + giọng/phụ đề/QC. Không hứa nhịp 2 tập/ngày nếu mọi cảnh đều donghua đầy đủ — cân nhắc donghua cho mở đầu/cao trào/Shorts, khung truyện tranh chuyển động lớp cho cảnh kể thường, hoặc giảm nhịp để giữ chiều sâu.

## 6. Checklist QC khuôn mặt/cảnh (từng cảnh, độc lập)

- [ ] Mặt khớp bảng tham chiếu (chính diện/3/4/nghiêng), không trẻ/già đi
- [ ] Tóc/râu nguyên kiểu, màu, độ rậm; không mọc/mất râu giữa cảnh
- [ ] Trang phục + phụ kiện đủ, đúng vị trí đeo/tay cầm, đúng màu nhận diện
- [ ] Không trùng mặt nhân vật khác; quần chúng không sao chép mặt nhân vật chính
- [ ] Tay/ngón/chi không thừa, mặt không méo khi quay đầu, mắt không lệch
- [ ] Bối cảnh/đạo cụ/ánh sáng khớp thẻ bối cảnh + cảnh kề; đếm đạo cụ/nhân vật đúng số
- [ ] Khung đầu khớp khung cuối cảnh trước (nối tiếp); tư thế cuối nối được cảnh sau
- [ ] Đầu clip không khựng/biến dạng (đã cắt 0,8–2s nếu có); nối không đóng băng ≥0,4s
- [ ] Không chữ/logo/watermark lạ; không overlay “Minh họa do AI vẽ”
- [ ] Xem tắt tiếng đọc được hành động/biểu cảm; xem có tiếng 1× trên điện thoại đạt

Ghi kết quả từng cảnh: **đạt / lệch ở đâu / sửa thế nào / số lần tạo lại**. Chưa đạt = chưa ghép final.

## 7. Xử lý cảnh lệch (thứ tự ưu tiên)

1. Lệch đầu clip → cắt bỏ đoạn khựng/biến dạng nếu phần còn lại đủ dài, mượt.
2. Lệch màu/ánh sáng nhẹ → chỉnh về bảng màu chuẩn địa điểm, đo/trích khung lại.
3. Lệch mặt/trang phục/bối cảnh/đạo cụ → **tạo lại cảnh** với thẻ + tham chiếu nguyên văn, giữ hành động/góc máy; QC lại cảnh sửa + 2 nối kề.
4. Tạo lại nhiều lần vẫn lệch → đơn giản hóa hành động/góc máy, hoặc báo chủ kênh; tuyệt đối không thay nhân vật/cảnh khác, không che bằng phụ đề.

## 8. Hồ sơ lưu mỗi tập

Thẻ nhân vật + bảng tham chiếu đã duyệt, thẻ bối cảnh/đạo cụ, bảng cảnh kèm prompt nguyên văn + khung đầu/cuối, checklist QC từng cảnh, điểm cắt/hòa cảnh, SHA-256 test/final. Lưu cùng thư mục tập (Drive: ảnh/clip gốc trong thư mục ảnh minh họa gốc; tài liệu trong thư mục mô tả–tài liệu).

## Timeline quan sát trực tiếp trong box chat (thời gian test thực tế, chốt 2026-12-17)

Trong thời gian test thực tế, chủ kênh quan sát tiến trình qua **timeline post trực tiếp lên box chat chính**, giống gửi video/hình: mỗi hình ảnh/clip **được tạo, thêm hoặc xử lý** đều post lên box chat để chủ kênh nhìn thấy ngay. Post chỉ để quan sát — **Muse vẫn làm tiếp theo tiến trình, không dừng chờ duyệt từng hình**; chủ kênh thấy sai thì can thiệp, Muse sửa theo can thiệp và ghi vào timeline.

**Định dạng mỗi post timeline (bắt buộc, ngắn gọn):**

```text
[TIMELINE HH:MM:SS Asia/Saigon] Tập [XX-tên] · Cảnh [C-..] · Tài sản [mã REF-/VP-/TP-/TT-/clip]
Trạng thái: tạo mới / thêm vào / đang xử lý / QC đạt / QC lệch / đang sửa / đã thay bản sửa
Liên kết: NV-.. ↔ VP-../TP-../TT-.. · DD-.. · mốc truyện [T] · [hồi tưởng nếu có]
Ghi chú: [một dòng: vừa làm gì, lệch ở đâu nếu có]
File: [đính kèm hình/clip trực tiếp trong box chat]
```

**Nhịp post gần thời gian thực:** tạo theo lô 5–8 cảnh nhưng **chia lô nhỏ để post** — xong tài sản/cảnh nào post ngay cảnh đó (hoặc cụm 2–3 tài sản liên tiếp nếu tạo song song xong cùng lúc), không gom cả lô/cả tập mới post một lần; post theo thứ tự hoàn thành thật, ghi rõ cảnh số mấy để chủ kênh đối chiếu diagram/ba sổ. Bản sửa post lại cùng mã tài sản kèm trạng thái "đã thay bản sửa", không xóa post cũ (giữ dấu vết trước–sau).

**Không dừng quy trình:** timeline không phải cổng duyệt; QC/test/final vẫn theo cổng G0–G7. Chỉ dừng/sửa khi chủ kênh can thiệp rõ hoặc QC lệch theo rule. Nếu box chat không post được file (lỗi/giới hạn dung lượng), post bản thu nhỏ/xem trước kèm ghi chú và lưu file gốc vào source, báo rõ trong post.

**Lưu timeline vào source gốc:** toàn bộ timeline của tập (danh sách post: thời gian, tập/cảnh/mã tài sản, trạng thái, liên kết, file, can thiệp của chủ kênh và cách xử lý) lưu thành `Timeline-quan-sat-tap-XX.md` trong `09-Source-goc/06-Du-lieu-dung-QC`, kèm mục lục SHA-256 khi gửi Drive.
