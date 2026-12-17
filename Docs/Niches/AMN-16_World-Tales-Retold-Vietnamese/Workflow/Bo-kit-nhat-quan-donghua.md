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

## 9. Sổ liên tục (Continuity Bible) — vật phẩm, trang phục, thương tích, thời gian

> Đây là bước các nhà sáng tạo donghua làm tiếp sau thẻ nhân vật/bảng tham chiếu: **khóa trạng thái theo thời gian truyện**. Thẻ nhân vật chốt "người này là ai"; sổ liên tục chốt "ở cảnh này người này đang mặc gì, cầm gì, bị thương ở đâu, đang ở mốc thời gian nào". Không có sổ này, vật phẩm đã mất sẽ tự xuất hiện lại, áo rách tự lành, vết thương nhảy vị trí.

### 9.1. Ba sổ bắt buộc mỗi tập (lập trước khi tạo cảnh, cập nhật mỗi khi kịch bản đổi)

**A. Sổ vật phẩm (Prop Ledger)** — mỗi vật phẩm kể chuyện một mã cố định:

| Mã | Vật phẩm + ảnh tham chiếu | Chủ sở hữu | Trạng thái theo cảnh | Vị trí cất/giữ | Điều kiện xuất hiện lại |
|---|---|---|---|---|---|
| P-01 | Ví dụ: đèn thần cũ, đồng thau xỉn, vòi dài | Aladdin | Cầm tay c.14–20 → cất trong nhà c.21–25 → bị pháp sư lấy c.26 | Hộc tủ nhà mẹ | Chỉ xuất hiện khi nhân vật tới lấy/mở tủ, đúng hình dáng P-01 |

Trạng thái hợp lệ duy nhất: `đang cầm / đeo trên người / cất tại [nơi] / cho người khác giữ / bị mất / bị phá hủy / chưa xuất hiện trong truyện`. Vật đã `bị mất/bị phá hủy` **cấm xuất hiện lại** trừ khi kịch bản có cảnh tìm thấy/sửa chữa rõ ràng. Vật cất lâu rồi lấy ra dùng ở cuối truyện phải **đúng nguyên hình dáng, màu, vết xước** như ảnh tham chiếu lần đầu — không tự mới, không đổi kiểu.

**B. Sổ trang phục (Wardrobe Ledger)** — mỗi bộ đồ một mã phiên bản:

| Mã | Bộ trang phục | Mặc từ cảnh → đến cảnh | Lý do đổi | Tình trạng (sạch/bẩn/ướt/rách/vá) |
|---|---|---|---|---|
| C-01 | Áo be + gi-lê nâu + dây thừng chéo ngực | c.1 → c.20 | Bộ mặc định | Sạch → bẩn bụi hang c.6–10 |
| C-02 | Áo lụa xanh + khăn vàng | c.21 → cuối | Mua mới sau khi giàu (cảnh mua/thay đồ phải có trong truyện) | Sạch; rách vai trái c.27, vá chỉ nâu từ c.29 |

Nhân vật mua/thay bộ khác: chỉ đổi từ cảnh thay đồ trở đi; cảnh trước giữ bộ cũ, cảnh sau không tự quay lại bộ cũ trừ khi có lý do (về nhà, cải trang). Áo rách/bẩn/ướt là **trạng thái có mốc**: ghi vị trí rách (vai trái, gấu phải…), mức bẩn; sau khi giặt/vá/thay phải có cảnh hoặc khoảng thời gian hợp lý, và vết vá (đường chỉ khác màu) **vẫn hiển thị** ở các cảnh sau, không tự biến mất.

**C. Sổ trạng thái cơ thể/thương tích (Body & Injury Ledger):**

| Mã | Thương tích/dấu vết | Vị trí chính xác | Gây ra ở cảnh | Diễn tiến bắt buộc | Kết thúc |
|---|---|---|---|---|---|
| I-01 | Vết chém nông | Cẳng tay trái, mặt ngoài | c.18 | c.18 máu + áo rách đúng vị trí đó → c.19 băng vải trắng → c.24 tháo băng, vết đỏ nhạt → c.30 sẹo mờ | Sẹo mờ giữ xuyên loạt nếu truyện ghi là sẹo |

Quy tắc: vết thương **không nhảy bên** (trái↔phải), không tự lành trong cùng ngày truyện, không biến mất khi chưa chữa; áo rách phải **trùng vị trí** vết thương; băng bó/thuốc/thay băng là đạo cụ có trạng thái như vật phẩm. Chữa lành xong: hoặc mất hẳn (thương nhẹ + đủ thời gian) hoặc thành sẹo cố định ghi vào thẻ nhân vật — chọn một, ghi sổ, giữ nhất quán các tập sau. Bẩn mặt, ướt tóc, mệt, đói, già đi theo thời gian truyện cũng ghi theo cùng cơ chế.

### 9.2. Mốc thời gian truyện và hồi tưởng (Timeline & Flashback)

Mỗi cảnh có hai tọa độ ghi trong bảng cảnh: **thứ tự chiếu** (cảnh 1, 2, 3… trên video) và **mốc thời gian truyện** (T0 = hiện tại mở đầu, T-10 năm, T+3 ngày…). Trạng thái nhân vật (tuổi, trang phục, vật phẩm, thương tích) lấy theo **mốc thời gian truyện**, không theo thứ tự chiếu.

Cảnh hồi tưởng bắt buộc:
1. **Neo thời gian rõ:** lời dẫn/thoại hoặc hình ảnh kích hoạt (nhìn vật phẩm, nghe câu nói) mở hồi tưởng; kết thúc quay về đúng khung/trạng thái hiện tại trước đó.
2. **Ảnh chụp trạng thái quá khứ:** diện mạo trẻ hơn đúng số năm (tóc, râu, dáng), trang phục/vật phẩm của thời đó, **chưa có** vật phẩm/vết thương/sẹo xảy ra sau mốc hồi tưởng; người đã mất còn sống, nhà chưa cháy còn nguyên — mọi thứ theo sổ tại mốc T đó.
3. **Dấu hiệu hình ảnh nhất quán toàn loạt:** chọn một bộ dấu hiệu cố định (ví dụ: màu ấm ngả vàng + viền mờ nhẹ + âm thanh vang xa) dùng cho mọi hồi tưởng, không đổi mỗi lần; hiện tại giữ màu chuẩn. Không dùng chữ "hồi tưởng" đè khung trừ khi chủ kênh duyệt.
4. **Không rò trạng thái:** thoát hồi tưởng, nhân vật trở lại đúng trang phục/thương tích/vật phẩm của hiện tại; QC kiểm tra khung đầu tiên sau hồi tưởng so với khung cuối trước hồi tưởng.

### 9.3. Khối STATE LOCK trong prompt cảnh

Mẫu prompt mục 3 bổ sung khối thứ ba, sinh tự động từ ba sổ theo cảnh — không viết tay tự do:

```text
STATE LOCK (cảnh [số], mốc truyện [T]): Costume [mã + tình trạng];
Props present: [mã + trạng thái + tay cầm/vị trí]; Props absent/forbidden:
[mã đã mất/chưa xuất hiện]; Injuries: [mã + vị trí + giai đoạn/băng bó];
Age/appearance offset: [tuổi tại mốc T]; Flashback: [không/có + dấu hiệu hình ảnh].
```

Cấm trong prompt phải liệt kê cả **vật/trạng thái không được xuất hiện** (đèn đã bị lấy, áo mới chưa mua, sẹo chưa có) — công cụ tạo hình hay tự thêm đạo cụ quen thuộc nếu không cấm rõ.

## 10. Quy trình hoàn chỉnh đầu–cuối (End-to-End Pipeline)

| Cổng | Việc | Điều kiện qua cổng |
|---|---|---|
| DG0 Kịch bản | Kịch bản 56–72 cảnh, mỗi cảnh ghi mốc thời gian truyện, hành động, thoại + thẻ diễn xuất | QC chiều sâu đạt; không giảng giữa truyện |
| DG1 Khóa tài sản | Thẻ nhân vật + bảng tham chiếu nhiều góc + thẻ bối cảnh/đạo cụ + ba sổ liên tục (vật phẩm/trang phục/thương tích) + bảng mốc hồi tưởng | Chủ kênh duyệt tạo hình; sổ phủ kín mọi cảnh |
| DG2 Bảng cảnh | Prompt từng cảnh = CHARACTER LOCK + SCENE LOCK + STATE LOCK nguyên văn, chỉ thay ACTION/CAMERA; khung đầu/cuối dự kiến | Rà prompt: không cảnh nào thiếu STATE LOCK |
| DG3 Tạo theo lô | Lô 5–8 cảnh cùng địa điểm/mốc thời gian, tạo song song; cảnh nối dùng khung cuối cảnh trước | Clip thô đủ lô |
| DG4 QC lô | Checklist mục 6 + QC liên tục mục 11; lệch tạo lại ngay trong lô, cập nhật sổ nếu kịch bản đổi | Lô đạt 100% |
| DG5 Ghép test | Cắt khựng 0,8–2s đầu, hòa cảnh 0,35s/hòa âm, giọng ghim + thẻ diễn xuất, phụ đề karaoke, nhạc gốc 10–15%, watermark trôi, chữ chạy; không overlay "Minh họa do AI vẽ" | Bản test đầy đủ cấu hình thấp |
| DG6 Duyệt test | Chủ kênh xem test: mạch truyện, mặt/trạng thái liên tục, giọng, nối cảnh, hồi tưởng | Chủ kênh duyệt mới dựng final |
| DG7 Final + đóng gói | Final Full HD 30fps (vidkit final/tương đương ghi rõ), Shorts sau bản dài duyệt, thumbnail riêng ngang/dọc, zip VI+EN, Drive + mục lục SHA-256, hồ sơ gồm ba sổ + checklist QC | QC khung nét 100%, quét giải mã sạch |

Tài sản dùng lại xuyên loạt: thẻ nhân vật, bảng tham chiếu, sổ vật phẩm/trang phục/thương tích và dấu hiệu hồi tưởng **kế thừa tập sau**, chỉ bổ sung phiên bản mới (C-03, P-05, I-02…) — không vẽ lại nhân vật từ đầu mỗi tập. Đổi tạo hình giữa loạt phải chủ kênh duyệt và ghi lý do vào sổ.

## 11. QC liên tục (bổ sung vào checklist mục 6, từng cảnh)

- [ ] Trang phục đúng mã phiên bản tại mốc truyện; bẩn/rách/vá đúng vị trí và giai đoạn
- [ ] Vật phẩm hiện diện đúng sổ: đủ món phải có, không món đã mất/chưa xuất hiện; tay cầm/vị trí cất đúng
- [ ] Thương tích đúng bên, đúng vị trí, đúng giai đoạn (máu/băng/vết đỏ/sẹo); áo rách trùng vị trí thương
- [ ] Tuổi/diện mạo đúng mốc thời gian truyện; hồi tưởng không rò vật phẩm/sẹo tương lai, dấu hiệu hồi tưởng đúng bộ chuẩn, khung trở về hiện tại khớp khung trước hồi tưởng
- [ ] So với cảnh kề cùng mốc: không tự đổi đồ, tự lành, tự mất/thêm đạo cụ giữa hai cảnh nối tiếp
- [ ] Mọi thay đổi trạng thái đều có cảnh gây ra (mua, mất, bị thương, chữa, vá) hoặc khoảng thời gian truyện hợp lý ghi trong sổ

Lệch liên tục xử lý như lệch mặt: tạo lại cảnh với STATE LOCK đúng, không che bằng phụ đề/cắt khung; nếu sổ sai thì sửa sổ trước, rồi rà lại mọi cảnh bị ảnh hưởng.

## 12. Checklist source gốc lên Google Drive (bắt buộc, chốt 2026-12-17)

Gửi Drive = gửi **toàn bộ source gốc** cùng video final. Mỗi tập tạo `09-Source-goc` với 7 thư mục con: `01-Kich-ban` (kịch bản VI/EN cuối + thẻ diễn xuất), `02-Prompt-tham-chieu-so-lien-tuc` (prompt nguyên văn từng cảnh, thẻ nhân vật/bảng tham chiếu, thẻ bối cảnh, ba sổ vật phẩm–trang phục–thương tích, bảng mốc hồi tưởng), `03-Anh-clip-canh-goc` (ảnh/clip cảnh độ phân giải gốc, bản cắt khựng, khung đầu/cuối), `04-Giong` (giọng từng câu VI/EN + hồ sơ 05b + thời lượng đo thật), `05-Nhac-phu-de` (nhạc gốc, phụ đề ASS/SRT), `06-Du-lieu-dung-QC` (bảng cảnh/timing, điểm cắt/hòa, cấu hình dựng, loudness, báo cáo QC hai vòng + QC liên tục), `07-Thumbnail-goc-tai-lieu-dang` (thumbnail gốc ngang/dọc VI/EN, tài liệu đăng).

Cổng DG7 bổ sung: chưa đủ checklist source gốc + mục lục SHA-256 (từng file: tên, độ dài nếu có, dung lượng, SHA-256, trạng thái) thì chưa coi là giao xong; mục thiếu ghi rõ lý do trong mục lục, không bỏ qua im lặng. Kiểm tra sau upload: đối chiếu số file/dung lượng Drive với mục lục.

## 13. Diagram liên kết nhân vật–vật phẩm–trạng thái (bắt buộc mỗi tập)

Mỗi tập lập `Diagram-tap-XX.md` theo mẫu `Diagram-lien-ket-nhan-vat-donghua.md` (Mermaid sửa/tái dùng + PNG xem nhanh): bản đồ chính nhân vật ↔ quan hệ/vật phẩm/trang phục/thương tích/địa điểm, vòng đời vật phẩm–trang phục–thương tích–quan hệ, timeline sự kiện gây thay đổi, cảnh ↔ mốc truyện/hồi tưởng, cảnh ↔ prompt/tham chiếu/STATE LOCK/QC/source Drive, nhân vật ↔ giọng/màu phụ đề, dòng sản xuất và thư mục source gốc. Mã ID liên kết chéo các sổ: `NV-` nhân vật, `VP-` vật phẩm, `TP-` trang phục, `TT-` thương tích, `DD-` địa điểm, `SK-` sự kiện, `C-` cảnh, `G-` giọng; nhãn mũi tên ghi quan hệ + cảnh + mốc truyện; nét liền = đang đúng, nét đứt = đã kết thúc/quá khứ, chấm đỏ = cấm xuất hiện. Dựng diagram khi khóa tài sản cùng các sổ liên tục, cập nhật cùng lúc khi kịch bản đổi, QC đối chiếu diagram + bảng tra trạng thái theo cảnh; diagram lệch sổ = chưa qua QC. Lưu diagram cùng hồ sơ tập/source gốc.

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

**Không dừng quy trình:** timeline không phải cổng duyệt; QC/test/final vẫn theo cổng DG0–DG7. Chỉ dừng/sửa khi chủ kênh can thiệp rõ hoặc QC lệch theo rule. Nếu box chat không post được file (lỗi/giới hạn dung lượng), post bản thu nhỏ/xem trước kèm ghi chú và lưu file gốc vào source, báo rõ trong post.

**Lưu timeline vào source gốc:** toàn bộ timeline của tập (danh sách post: thời gian, tập/cảnh/mã tài sản, trạng thái, liên kết, file, can thiệp của chủ kênh và cách xử lý) lưu thành `Timeline-quan-sat-tap-XX.md` trong `09-Source-goc/06-Du-lieu-dung-QC`, kèm mục lục SHA-256 khi gửi Drive.
