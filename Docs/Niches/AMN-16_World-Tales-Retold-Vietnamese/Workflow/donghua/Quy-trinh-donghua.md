# QUY TRÌNH + RULE DONGHUA HOÀN CHỈNH — AMN-16 (TÀI LIỆU DUY NHẤT)

> **Kênh/ngách:** Thế Giới Truyện Cổ Tích — AMN-16, truyện cổ thế giới kể lại (tiếng Việt, bản tiếng Anh song song).
> **Địa vị tài liệu:** quy trình duy nhất cho **nhánh donghua 3D**. Nhánh này **chỉ chạy khi chủ kênh ra lệnh riêng** (mặc định của AMN-16 là ảnh tĩnh comic-panel). Cổng `DG0–DG7` là các bước chi tiết bên trong Cổng 0–6 ở [rules/01 §4](../../rules/01_EDITORIAL_RULES.md): DG0 thuộc Cổng 1; DG1 thuộc Cổng 2; DG2–DG6 thuộc Cổng 3–4; DG4 và QC hai vòng thuộc Cổng 5; DG7 thuộc Cổng 6. Hai bên lệch nhau thì rules/01 §4 thắng.
> **Chuẩn đã duyệt làm mốc:** bản ghép 5 cảnh Ali Baba (cửa hang mở → vào hang → xúc vàng → dắt lừa ra, cửa khép → đường núi về làng), nhân vật nhất quán, cắt khựng đầu 0,8–2s, hòa cảnh 0,35s.
> **Nguyên tắc gốc:** kể chuyện có chiều sâu là chủ đề; kiến thức chỉ đóng khung. Kỹ thuật phục vụ truyện, không thay truyện.

---

## 0. Mười nguyên tắc không thương lượng

1. **Hỏi kênh/ngôn ngữ trước, viết kịch bản sau** (mục 1).
2. **Khóa trước, tạo sau:** chưa duyệt thẻ nhân vật + bảng tham chiếu + thẻ bối cảnh + ba sổ liên tục + diagram thì không tạo cảnh nào.
3. **Nguyên văn, không diễn đạt lại:** prompt dán nguyên văn `CHARACTER LOCK` + `SCENE LOCK` + `STATE LOCK`; chỉ thay `ACTION` và `CAMERA`. Viết lại bằng lời khác = trôi mặt.
4. **Một nhân vật = một khuôn mặt, một bộ trang phục (theo phiên bản), một bộ phụ kiện xuyên tập/loạt. Một địa điểm = một bố cục, một bảng màu, một hướng sáng.**
5. **Một cảnh = một hành động = một clip;** khung cuối cảnh trước = khung đầu cảnh sau (cùng địa điểm/thời gian).
6. **Mọi thay đổi trạng thái phải có sự kiện gây ra** (mua, cho, mất, bị thương, chữa, vá, tìm lại). Không có sự kiện mà trạng thái đổi = lỗi liên tục.
7. **Lệch là tạo lại cảnh đó,** không vá bằng cắt khung/phụ đề/che mặt/thay nhân vật khác.
8. **Song song theo lô, QC theo lô, hai vòng QC độc lập** trước khi giao (mục 9). Không tự viết tự duyệt.
9. **Test cấu hình thấp duyệt trước, final Full HD sau;** Shorts chỉ làm sau khi bản dài được duyệt.
10. **Giao = video + thumbnail + tài liệu đăng + zip VI–EN + toàn bộ source gốc trên Drive kèm mục lục SHA-256.** Thiếu mục nào ghi rõ lý do, không bỏ qua im lặng.

---

## 1. Cổng DG0 — Kênh, ngôn ngữ và kịch bản chiều sâu 56–72 cảnh

### 1.1. Hỏi kênh/ngôn ngữ (bắt buộc, trước khi viết kịch bản)

- Trước mỗi tập/video, hỏi và ghi vào hồ sơ tập: **kênh nào, ngôn ngữ nào, tên kênh + URL/handle chính xác**. Sẽ có nhiều kênh và nhiều ngôn ngữ; **tuyệt đối không tự bịa tên kênh/URL**.
- Kênh tiếng Việt hiện tại: **Thế Giới Truyện Cổ Tích**. Kênh tiếng Anh: **World of Fairy Tales** (URL/handle chỉ dùng khi chủ kênh đã cung cấp; chưa có thì ghi "chưa cung cấp", không suy đoán).
- Tên kênh/ngôn ngữ quyết định: lời mời đăng ký trong video (CTA đầu/giữa/cuối + credits), watermark, mô tả, thumbnail. Đổi kênh/ngôn ngữ giữa chừng = rà lại toàn bộ các mục này.

### 1.2. Kịch bản 56–72 cảnh, kể chuyện chiều sâu

- Video dài **56–72 cảnh**, mỗi nhịp truyện một cảnh; kể **trong khoảnh khắc**, không tóm tắt giai đoạn đời. Cảnh quan trọng có chuyển động/bố cục khung rõ, điểm nhìn và phản ứng nhân vật đọc được ngay — chuẩn hình động theo video mẫu chủ kênh duyệt (nhân vật diễn xuất trong khung, chữ nổi bật, nhịp nhanh cuốn hút), không chỉ tranh tĩnh phóng to/thu nhỏ.
- **Đóng khung kiến thức đầu–cuối tối đa 2+1 cảnh;** nhân vật trong truyện không giảng truyền bản; **người thật không bịa thoại trực tiếp** — không có nguồn thì chuyển thành lời người dẫn. Nguồn đọc thật ghi credits; không ghi ngày tháng/sự kiện không nguồn lên hình/tiếng/phụ đề.
- **Cấm người dẫn rút bài học/đạo lý cuối cảnh.**
- **Đối thoại:** cảnh quan trọng tối thiểu **3 lượt trao đổi**; duyên dáng, hài, trêu chọc/gay cấn trong từng câu (không phải 1 câu đùa/cảnh); thoại dài nhiều lượt được chấp nhận kèm thêm cảnh/thời lượng.
- **Gay cấn/hook:** không báo trước kết cục/thân phận; **hook có tiếng từ giây đầu**, không thẻ tiêu đề câm.
- Mỗi cảnh trong kịch bản ghi đủ: số cảnh (thứ tự chiếu), **mốc thời gian truyện** (T0, T−10 năm, T+3 ngày…), địa điểm, nhân vật có mặt, một hành động chính (bắt đầu → diễn → tư thế kết nối cảnh sau), thoại từng dòng + **thẻ diễn xuất** (mục 8.1), sự kiện `SK-` gây thay đổi trạng thái nếu có.
- Ngôn ngữ truyện tranh khi dựng khung: viết ô chủ → tác nhân chen → phản ứng/hệ quả → reset, hoặc chỉ rõ vì sao giữ toàn khung; chốt điểm nhìn, diễn xuất, bố cục và nhịp âm trước khi chọn ảnh/FX.

**Điều kiện qua DG0:** QC vòng 1 (kịch bản/logic/lặp/chiều sâu, mục 9) đạt; đếm cảnh trong 56–72; dòng giảng giữa truyện = 0; hook có tiếng từ giây đầu.

---

## 2. Cổng DG1 — Khóa tài sản: thẻ nhân vật, bảng tham chiếu, bối cảnh

### 2.1. Thẻ nhân vật (Character Card) — điền 1 lần, dùng xuyên loạt

Mỗi nhân vật một thẻ, duyệt xong **không sửa**; dùng nguyên văn cho mọi cảnh:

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

- Ví dụ đã duyệt (Ali Baba): mặt nam trưởng thành, tóc đen, râu ngắn; áo be, gi-lê nâu, dây thừng chéo ngực; ba con lừa chở củi là đạo cụ cố định đi kèm.
- **Thẻ phụ cho nhân vật phụ/quần chúng:** ghi rõ "khác khuôn mặt nhân vật chính" (chống trùng mặt — anti-duplication), số lượng cố định từng cảnh, trang phục đồng phục theo nhóm (ví dụ: bốn mươi tên cướp — khăn đen, áo tối, không ai trùng mặt Ali Baba/Cassim).
- **Cấm:** đổi diễn viên/khuôn mặt, trẻ/già đi, đổi màu tóc/râu, tự mọc/mất râu giữa cảnh, đổi trang phục không có lý do trong truyện, thêm/mất phụ kiện, nhân vật phụ thành bản sao mặt nhân vật chính, thêm ngón tay/chi thừa, mặt méo khi quay đầu.
- Nhân vật thần/phép phải phân biệt cứng trong thẻ: ví dụ thần đèn là khói xanh **từ đèn**, thần nhẫn là khói bạc-vàng **từ nhẫn**, pháp sư là người thật **không khói** — không bao giờ thay thế lẫn nhau.

### 2.2. Bảng tham chiếu nhiều góc (Reference Sheet)

Tạo **trước** cảnh đầu tiên, chủ kênh duyệt, lưu cùng hồ sơ tập:

| Tấm | Nội dung bắt buộc |
|---|---|
| Mặt | Chính diện, 3/4 trái, 3/4 phải, nghiêng; biểu cảm trung tính + vui/sợ/giận (cùng một cấu trúc mặt) |
| Toàn thân | Trước, sau, 3/4; thấy rõ trang phục + phụ kiện + vị trí đeo |
| Cận chi tiết | Trang phục, phụ kiện kể chuyện (đèn, nhẫn, bao vàng…), bàn tay cầm đạo cụ |
| Bối cảnh chính | Toàn cảnh từng địa điểm, góc máy sẽ dùng, đạo cụ cố định, bảng màu + hướng sáng |
| Nhóm nhân vật | Ảnh đứng cạnh nhau chốt tỉ lệ chiều cao + chống trùng mặt |

- **Chủ kênh tự thêm khuôn mặt:** chủ kênh có thể tự cung cấp/thêm ảnh khuôn mặt tham chiếu cho nhân vật (mặt mẫu do chủ kênh chọn) vào bảng tham chiếu. Khuôn mặt chủ kênh thêm vào được ghi rõ nguồn trong hồ sơ, đưa vào đủ các góc/biểu cảm như mọi tấm tham chiếu khác, và **chỉ trở thành chuẩn sau khi chủ kênh duyệt**; từ lúc duyệt, nó là khuôn mặt khóa cứng của nhân vật đó — mọi cảnh trích nguyên văn/đính kèm như thẻ nhân vật, không tự thay mặt khác, không trộn hai khuôn mặt cho một nhân vật. Muốn đổi khuôn mặt đã duyệt = duyệt lại bảng tham chiếu + tạo lại các cảnh đã làm.
- Quy tắc dùng: mọi lần tạo cảnh đính kèm tấm tham chiếu tương ứng (mặt khi cận, toàn thân khi toàn cảnh, bối cảnh khi đổi địa điểm). Đổi tạo hình = chủ kênh duyệt lại bảng + tạo lại cảnh đã làm.

### 2.3. Thẻ bối cảnh, đạo cụ, ánh sáng

- Mỗi địa điểm chốt: kiến trúc/bố cục, vị trí cửa/sổ/đạo cụ lớn, vật liệu, bảng màu, thời điểm trong ngày, hướng và màu ánh sáng, thời tiết.
- Đạo cụ kể chuyện chốt hình dáng, kích thước tương đối, màu, vị trí xuất hiện; **số lượng không tự tăng/giảm** (ví dụ: ba con lừa ở mọi cảnh có lừa).
- Cảnh nối tiếp cùng địa điểm/thời gian: giữ nguyên bố cục, ánh sáng, vị trí đạo cụ, trang phục; chỉ hành động thay đổi. Đổi địa điểm/thời gian phải có nhịp chuyển cảnh rõ; không nhảy sáng–tối, nắng–mưa trong cùng một hành động.

---

## 3. Ba sổ liên tục + hồi tưởng (Continuity Bible)

Thẻ nhân vật chốt "người này là ai"; ba sổ chốt "ở cảnh này người này mặc gì, cầm gì, bị thương ở đâu, ở mốc thời gian nào". Lập **trước khi tạo cảnh**, cập nhật mỗi khi kịch bản đổi, kế thừa xuyên loạt (chỉ thêm phiên bản mới, không vẽ lại nhân vật từ đầu mỗi tập).

### 3.1. Sổ vật phẩm (Prop Ledger)

Mỗi vật phẩm kể chuyện một mã cố định: mã, vật phẩm + ảnh tham chiếu, chủ sở hữu, trạng thái theo cảnh, vị trí cất/giữ, điều kiện xuất hiện lại.

- Trạng thái hợp lệ duy nhất: `đang cầm / đeo trên người / cất tại [nơi] / cho người khác giữ / bị mất / bị phá hủy / chưa xuất hiện trong truyện`. Tại một thời điểm chỉ một trạng thái.
- Vật đã `bị mất/bị phá hủy` **cấm xuất hiện lại** trừ khi kịch bản có cảnh tìm thấy/sửa chữa rõ ràng. Vật cất lâu lấy ra dùng ở cuối truyện phải **đúng nguyên hình dáng, màu, vết xước** như ảnh tham chiếu lần đầu — không tự mới, không đổi kiểu.

### 3.2. Sổ trang phục (Wardrobe Ledger)

Mỗi bộ đồ một mã phiên bản: mã, bộ trang phục, mặc từ cảnh → đến cảnh, lý do đổi, tình trạng (sạch/bẩn/ướt/rách/vá).

- Mua/thay bộ khác chỉ đổi **từ cảnh thay đồ trở đi** (cảnh mua/thay đồ phải có trong truyện hoặc khoảng thời gian hợp lý ghi sổ); cảnh sau không tự quay lại bộ cũ trừ lý do rõ (về nhà, cải trang, hồi tưởng).
- Áo rách/bẩn/ướt là **trạng thái có mốc**: ghi vị trí (vai trái, gấu phải…), mức độ; sau giặt/vá/thay phải hợp lý theo thời gian truyện; vết vá (đường chỉ khác màu) **vẫn hiển thị** ở các cảnh sau, không tự lành/tự sạch giữa hai cảnh nối tiếp.

### 3.3. Sổ trạng thái cơ thể/thương tích (Body & Injury Ledger)

Mã, thương tích/dấu vết, **vị trí chính xác (bên trái/phải)**, cảnh gây ra, diễn tiến bắt buộc, kết thúc.

- Diễn tiến một chiều theo thời gian truyện: máu → băng bó/thay băng → tháo băng, vết đỏ nhạt → sẹo mờ **hoặc** mất hẳn (thương nhẹ + đủ thời gian) — chọn một, ghi sổ, giữ nhất quán; sẹo cố định ghi vào thẻ nhân vật xuyên loạt.
- Vết thương **không nhảy bên**, không tự lành trong cùng ngày truyện, không biến mất khi chưa chữa; **áo rách phải trùng vị trí vết thương**; băng bó/thuốc là đạo cụ có trạng thái như vật phẩm. Bẩn mặt, ướt tóc, mệt, đói, già đi theo thời gian truyện ghi cùng cơ chế.

### 3.3a. Mẫu bảng ba sổ

**A. Sổ vật phẩm (Prop Ledger)** — mỗi vật phẩm kể chuyện một mã cố định:

| Mã | Vật phẩm + ảnh tham chiếu | Chủ sở hữu | Trạng thái theo cảnh | Vị trí cất/giữ | Điều kiện xuất hiện lại |
|---|---|---|---|---|---|
| VP-01 | Ví dụ: đèn thần cũ, đồng thau xỉn, vòi dài | Aladdin | Cầm tay c.14–20 → cất trong nhà c.21–25 → bị pháp sư lấy c.26 | Hộc tủ nhà mẹ | Chỉ xuất hiện khi nhân vật tới lấy/mở tủ, đúng hình dáng VP-01 |

Trạng thái hợp lệ duy nhất: `đang cầm / đeo trên người / cất tại [nơi] / cho người khác giữ / bị mất / bị phá hủy / chưa xuất hiện trong truyện`. Vật đã `bị mất/bị phá hủy` **cấm xuất hiện lại** trừ khi kịch bản có cảnh tìm thấy/sửa chữa rõ ràng. Vật cất lâu rồi lấy ra dùng ở cuối truyện phải **đúng nguyên hình dáng, màu, vết xước** như ảnh tham chiếu lần đầu — không tự mới, không đổi kiểu.

**B. Sổ trang phục (Wardrobe Ledger)** — mỗi bộ đồ một mã phiên bản:

| Mã | Bộ trang phục | Mặc từ cảnh → đến cảnh | Lý do đổi | Tình trạng (sạch/bẩn/ướt/rách/vá) |
|---|---|---|---|---|
| TP-01 | Áo be + gi-lê nâu + dây thừng chéo ngực | c.1 → c.20 | Bộ mặc định | Sạch → bẩn bụi hang c.6–10 |
| TP-02 | Áo lụa xanh + khăn vàng | c.21 → cuối | Mua mới sau khi giàu (cảnh mua/thay đồ phải có trong truyện) | Sạch; rách vai trái c.27, vá chỉ nâu từ c.29 |

Nhân vật mua/thay bộ khác: chỉ đổi từ cảnh thay đồ trở đi; cảnh trước giữ bộ cũ, cảnh sau không tự quay lại bộ cũ trừ khi có lý do (về nhà, cải trang). Áo rách/bẩn/ướt là **trạng thái có mốc**: ghi vị trí rách (vai trái, gấu phải…), mức bẩn; sau khi giặt/vá/thay phải có cảnh hoặc khoảng thời gian hợp lý, và vết vá (đường chỉ khác màu) **vẫn hiển thị** ở các cảnh sau, không tự biến mất.

**C. Sổ trạng thái cơ thể/thương tích (Body & Injury Ledger):**

| Mã | Thương tích/dấu vết | Vị trí chính xác | Gây ra ở cảnh | Diễn tiến bắt buộc | Kết thúc |
|---|---|---|---|---|---|
| TT-01 | Vết chém nông | Cẳng tay trái, mặt ngoài | c.18 | c.18 máu + áo rách đúng vị trí đó → c.19 băng vải trắng → c.24 tháo băng, vết đỏ nhạt → c.30 sẹo mờ | Sẹo mờ giữ xuyên loạt nếu truyện ghi là sẹo |

Quy tắc: vết thương **không nhảy bên** (trái↔phải), không tự lành trong cùng ngày truyện, không biến mất khi chưa chữa; áo rách phải **trùng vị trí** vết thương; băng bó/thuốc/thay băng là đạo cụ có trạng thái như vật phẩm. Chữa lành xong: hoặc mất hẳn (thương nhẹ + đủ thời gian) hoặc thành sẹo cố định ghi vào thẻ nhân vật — chọn một, ghi sổ, giữ nhất quán các tập sau. Bẩn mặt, ướt tóc, mệt, đói, già đi theo thời gian truyện cũng ghi theo cùng cơ chế.

### 3.4. Mốc thời gian truyện và hồi tưởng

- Mỗi cảnh hai tọa độ: **thứ tự chiếu** và **mốc thời gian truyện**. Trạng thái nhân vật (tuổi, trang phục, vật phẩm, thương tích) lấy theo **mốc truyện**, không theo thứ tự chiếu.
- Hồi tưởng bắt buộc: (1) **neo mở/đóng rõ** — lời dẫn/thoại hoặc hình ảnh kích hoạt (nhìn vật phẩm, nghe câu nói) mở hồi tưởng, kết thúc quay về đúng khung/trạng thái hiện tại trước đó; (2) **ảnh chụp trạng thái quá khứ** — trẻ hơn đúng số năm (tóc, râu, dáng), trang phục/vật phẩm thời đó, **chưa có** vật phẩm/vết thương/sẹo xảy ra sau mốc hồi tưởng, người đã mất còn sống, nhà chưa cháy còn nguyên; (3) **một bộ dấu hiệu hình ảnh cố định toàn loạt** (ví dụ: màu ấm ngả vàng + viền mờ nhẹ + âm thanh vang xa), không đổi mỗi lần, không dùng chữ "hồi tưởng" đè khung trừ khi chủ kênh duyệt; (4) **không rò trạng thái** — thoát hồi tưởng trở lại đúng trang phục/thương tích/vật phẩm hiện tại, QC khung đầu tiên sau hồi tưởng so với khung cuối trước hồi tưởng.

### 3.5. Diagram liên kết nhân vật–vật phẩm–trạng thái (bắt buộc mỗi tập)

Mỗi tập lập `Diagram-tap-XX.md` (Mermaid sửa/tái dùng + PNG xem nhanh nếu có) ở cổng DG1 cùng ba sổ, cập nhật cùng lúc khi kịch bản đổi:

- **Nội dung:** bản đồ chính nhân vật ↔ quan hệ/vật phẩm/trang phục/thương tích/địa điểm; vòng đời vật phẩm–trang phục–thương tích–quan hệ; timeline sự kiện `SK-` gây thay đổi (trạng thái trước → sau); cảnh ↔ mốc truyện/hồi tưởng; cảnh ↔ prompt/tham chiếu/STATE LOCK/QC/source Drive; nhân vật ↔ giọng/màu phụ đề; dòng DG0–DG7; thư mục `09-Source-goc`; bảng tra trạng thái theo cảnh (đủ 56–72 dòng, gồm bảng cấm tương lai cho hồi tưởng).
- **Mã ID liên kết chéo, không tái dùng, không xóa hộp đã kết thúc:** `NV-` nhân vật, `VP-` vật phẩm, `TP-` trang phục (phiên bản mới thêm hậu tố chữ, ví dụ `TP-01 → TP-01b` sau khi vá), `TT-` thương tích, `DD-` địa điểm, `SK-` sự kiện, `C-` cảnh, `TG-/T` mốc truyện, `G-` giọng, `REF-` bảng tham chiếu, `PRM-` prompt, `QC-` kết quả QC, `SRC-` source Drive.
- **Nhãn mũi tên** ghi quan hệ + cảnh bắt đầu–kết thúc + mốc truyện (ví dụ `đeo ngón trỏ phải (c.12–c.31, T0)`). **Nét liền** = đang đúng, **nét đứt** = đã kết thúc/quá khứ/hồi tưởng, **chấm đỏ** = cấm xuất hiện, **nét dày** = khóa cứng (nhân vật ↔ giọng, nhân vật ↔ mặt tham chiếu).
- **Màu hộp chuẩn toàn loạt:** nhân vật chính xanh dương nhạt bo tròn (phụ nhạt hơn), vật phẩm vàng nhạt, trang phục tím nhạt, thương tích đỏ nhạt, địa điểm xanh lá nhạt, sự kiện cam nhạt hình thoi, cảnh xám nhạt, mốc thời gian nâu vàng nhạt bo tròn, giọng/màu phụ đề hồng nhạt, khối sản xuất xám xanh nhạt.
- Muốn biết trạng thái tại một cảnh: tìm hộp `C-xx` → đi theo mọi mũi tên chạm vào cảnh → đối chiếu STATE LOCK. Muốn biết vì sao vật biến mất: đi ngược mũi tên tới sự kiện `SK-xx`.
- **Diagram lệch sổ = chưa qua QC.** Lưu diagram vào `09-Source-goc/02-Prompt-tham-chieu-so-lien-tuc` cùng ba sổ. Thực thể kế thừa loạt (sẹo, vật còn giữ, quan hệ) đánh dấu `kế thừa`.

**Điều kiện qua DG1:** chủ kênh duyệt tạo hình (thẻ + bảng tham chiếu, gồm khuôn mặt chủ kênh tự thêm nếu có); ba sổ + diagram phủ kín mọi cảnh, mọi vật/trang phục/thương tích trong sổ đều có hộp trong diagram và ngược lại.

---

## 4. Cổng DG2 — Bảng cảnh và prompt nguyên văn (STATE LOCK)

Mẫu prompt cảnh duy nhất; chỉ sửa `ACTION` + `CAMERA` giữa các cảnh cùng nhân vật/địa điểm:

```text
[CHARACTER LOCK nguyên văn của mọi nhân vật trong cảnh]
[SCENE LOCK: địa điểm, bố cục, đạo cụ cố định + số lượng, bảng màu,
 thời điểm, hướng/màu ánh sáng, thời tiết — nguyên văn theo thẻ bối cảnh]
STATE LOCK (cảnh [số], mốc truyện [T]): Costume [mã + tình trạng];
Props present: [mã + trạng thái + tay cầm/vị trí]; Props absent/forbidden:
[mã đã mất/chưa xuất hiện]; Injuries: [mã + vị trí + giai đoạn/băng bó];
Age/appearance offset: [tuổi tại mốc T]; Flashback: [không/có + dấu hiệu hình ảnh].
ACTION: [một hành động chính: bắt đầu → diễn → tư thế kết nối cảnh sau]
CAMERA: [một chuyển động: đẩy vào / lia / theo nhân vật; khổ ngang 16:9]
STYLE LOCK: 3D donghua semi-realistic, cinematic light, consistent
 character design, no text, no logo, no watermark, no subtitle.
START FRAME: [mô tả/ảnh khung đầu]  END FRAME: [tư thế kết thúc]
```

- `STATE LOCK` **sinh từ ba sổ + diagram theo từng cảnh**, không viết tay tự do; thiếu STATE LOCK = chưa tạo cảnh. Phải liệt kê cả **vật/trạng thái cấm xuất hiện** (đèn đã bị lấy, áo mới chưa mua, sẹo chưa có) — công cụ tạo hình hay tự thêm đạo cụ quen thuộc nếu không cấm rõ.
- Biểu cảm cảnh ghi trong `ACTION` (cơ mặt biến đổi, cấu trúc mặt giữ nguyên).
- Ghi hồ sơ từng cảnh: prompt nguyên văn, tham chiếu đã đính, số lần tạo lại, điểm cắt khựng. Kịch bản đổi ở bất kỳ cổng nào → sửa sự kiện/sổ/diagram trước, sinh lại STATE LOCK các cảnh bị ảnh hưởng, rà lại cảnh sau điểm đổi.

**Điều kiện qua DG2:** rà prompt đủ 56–72 cảnh, không cảnh nào thiếu CHARACTER/SCENE/STATE LOCK nguyên văn; khung đầu/cuối dự kiến nối được.

---

## 5. Cổng DG3 — Tạo cảnh song song theo lô, khung đầu–khung cuối

- Chia **lô 5–8 cảnh** cùng địa điểm/nhân vật/mốc thời gian; **tạo song song cả lô** (nhiều cảnh cùng lúc, không tuần tự từng cảnh). Hành động phức tạp tách thành 2 cảnh nối khung.
- **Khung cuối cảnh trước = khung đầu cảnh sau** (cùng địa điểm/thời gian): trích khung cuối đã QC đạt của cảnh trước làm khung đầu cảnh sau — tư thế, hướng nhìn, vị trí đạo cụ, ánh sáng khớp tuyệt đối. Đây là khóa nối cảnh mạnh nhất.
- Cảnh mới địa điểm: tạo ảnh khung đầu từ bảng tham chiếu bối cảnh, duyệt rồi mới tạo chuyển động.
- Tư thế kết thúc mỗi cảnh phải "nối được": không kết thúc giữa cú quay mặt nhanh/mắt nhắm/tay che mặt. Hướng di chuyển liên tục: đi trái→phải thì cảnh sau giữ hướng, trừ nhịp quay đầu rõ trong hành động.
- Máy quay: **một chuyển động chính mỗi cảnh** (đẩy vào/lia/theo nhân vật), mượt, không giật, không zoom qua lại gây chóng mặt; tốc độ chuyển động và hướng nhìn liên tục qua điểm nối.
- Hình ảnh mỗi cảnh riêng, khổ ngang, full khung, không bóp/méo/trụ mờ, người nói có mặt trong khung; cảnh tĩnh/ảnh nền (nếu dùng ngoài clip donghua) ≥2560×1440. Không chữ/logo/watermark lạ do công cụ tự sinh trên khung hình.
- **Thời gian thật, không hứa ẩu:** 1 cảnh donghua ~8s từng mất ~12 phút khi làm tuần tự + kiểm tra; song song theo lô rút ngắn rõ rệt ở khâu tạo (5 cảnh mẫu làm trong vài phút), nhưng vẫn phải tính cảnh hỏng tạo lại + giọng/phụ đề/QC. Không hứa nhịp 2 tập/ngày nếu mọi cảnh đều donghua đầy đủ — cân nhắc donghua cho mở đầu/cao trào/Shorts, khung truyện tranh chuyển động lớp cho cảnh kể thường, hoặc giảm nhịp để giữ chiều sâu; quyết định ghi hồ sơ, không tự cắt chiều sâu để kịp nhịp.

### 5.1. Timeline quan sát trực tiếp trong box chat (thời gian test thực tế)

- Mỗi hình ảnh/clip **được tạo, thêm hoặc xử lý** đều **post lên box chat chính** giống gửi video/hình để chủ kênh quan sát timeline gần thời gian thực. **Post chỉ để quan sát — Muse vẫn làm tiếp theo tiến trình DG0–DG7, không dừng chờ duyệt từng hình**; chủ kênh thấy sai thì can thiệp, Muse sửa theo can thiệp và ghi vào timeline.
- **Chia lô nhỏ để post:** tạo theo lô 5–8 cảnh nhưng xong tài sản/cảnh nào post ngay cảnh đó (hoặc cụm 2–3 tài sản liên tiếp nếu tạo song song xong cùng lúc), không gom cả lô/cả tập mới post một lần; post theo thứ tự hoàn thành thật. Bản sửa post lại cùng mã tài sản kèm trạng thái "đã thay bản sửa", không xóa post cũ (giữ dấu vết trước–sau).
- Định dạng mỗi post (bắt buộc, ngắn gọn):

```text
[TIMELINE HH:MM:SS Asia/Saigon] Tập [XX-tên] · Cảnh [C-..] · Tài sản [mã REF-/VP-/TP-/TT-/clip]
Trạng thái: tạo mới / thêm vào / đang xử lý / QC đạt / QC lệch / đang sửa / đã thay bản sửa
Liên kết: NV-.. ↔ VP-../TP-../TT-.. · DD-.. · mốc truyện [T] · [hồi tưởng nếu có]
Ghi chú: [một dòng: vừa làm gì, lệch ở đâu nếu có]
File: [đính kèm hình/clip trực tiếp trong box chat]
```

- Nếu box chat không post được file (lỗi/giới hạn dung lượng), post bản thu nhỏ/xem trước kèm ghi chú, lưu file gốc vào source, báo rõ trong post.
- Toàn bộ timeline của tập lưu thành `Timeline-quan-sat-tap-XX.md` trong `09-Source-goc/06-Du-lieu-dung-QC` (thời gian, tập/cảnh/mã tài sản, trạng thái, liên kết, file, can thiệp của chủ kênh và cách xử lý), kèm mục lục SHA-256 khi gửi Drive.

---

## 6. Ghép cảnh: cắt khựng đầu, hòa cảnh

- **Cắt khựng đầu:** kiểm tra **0,8–2 giây đầu** mỗi clip; đoạn đứng hình/giật/mặt biến dạng cắt bỏ trước khi ghép (chuẩn đã duyệt: cảnh đầu cắt 2s, các cảnh sau cắt 0,8s). Chỉ cắt khi phần còn lại đủ dài và mượt; không đủ thì tạo lại cảnh.
- **Hòa cảnh 0,35s** kèm hòa âm thanh tương ứng, hoặc cắt cứng đúng nhịp chuyển động nếu hòa gây bóng chồng khó chịu; **không để khung đóng băng ≥0,4s** ở điểm nối.
- Âm thanh môi trường liên tục qua điểm nối. Điểm nối QC riêng: xem tốc độ thật + tua chậm, không đảo hướng, bóng chồng hòa cảnh không quá mức.
- Ghi hồ sơ: điểm cắt khựng và điểm hòa/cắt cứng từng nối cảnh.

### 6.1. Xử lý cảnh lệch (thứ tự ưu tiên)

1. Lệch đầu clip → cắt đoạn khựng/biến dạng nếu phần còn lại đủ dài, mượt.
2. Lệch màu/ánh sáng nhẹ → chỉnh về bảng màu chuẩn địa điểm, đo/trích khung lại.
3. Lệch mặt/trang phục/bối cảnh/đạo cụ/liên tục → **tạo lại cảnh** với thẻ + tham chiếu + STATE LOCK nguyên văn, giữ hành động/góc máy; QC lại cảnh sửa + 2 nối kề. Nếu sổ sai thì sửa sổ/diagram trước, rồi rà mọi cảnh bị ảnh hưởng.
4. Tạo lại nhiều lần vẫn lệch → đơn giản hóa hành động/góc máy, hoặc báo chủ kênh; tuyệt đối không thay nhân vật/cảnh khác, không che bằng phụ đề/cắt khung.

---

## 7. Thứ tự dựng sau khi ghép cảnh

Ghép hình xong mới gắn âm thanh và lớp chữ theo đúng thứ tự: giọng ghim + thẻ diễn xuất → phụ đề karaoke khóa theo thời lượng giọng thật → nhạc gốc đo trong bản trộn → watermark trôi + ticker → kiểm tra không overlay AI. Chi tiết từng lớp ở mục 8; QC hai vòng ở mục 9; test/final/Shorts/thumbnail ở mục 10.

## 8. Giọng ghim, thẻ diễn xuất, phụ đề karaoke, nhạc, watermark, ticker

### 8.1. Giọng ghim + thẻ diễn xuất

- **Một nhân vật một giọng ghim xuyên tập/loạt**, ghi bảng gán giọng + thẻ cá tính trong hồ sơ giọng 05b; người dẫn một giọng/màu riêng không trùng nhân vật. Đổi giọng giữa tập = lỗi, sửa bằng tạo lại dòng, không đổi bảng gán. Tốc độ tham chiếu 1,5× (KPI tham chiếu, không phải luật cứng; không đọc quá nhanh, không méo cao độ).
- **Thẻ diễn xuất bắt buộc từng dòng thoại:** biểu cảm/cảm xúc (vui, sợ, thì thầm, giận, trêu chọc, gay cấn…), cường độ 1–3, điểm ngắt, từ nhấn, khoảng lặng; **không thẻ không tạo giọng**. Hài/gay cấn nằm trong ngữ điệu từng câu, không chỉ ở câu đùa.
- **Đo thời lượng thật từng dòng kể cả hook** trước khi dựng; khóa hình/phụ đề/karaoke theo thời lượng giọng thật, không ước lượng hook (sai lệch hook làm lệch toàn video). Tổng thời lượng phải khớp tổng giọng + màn cuối. Phát âm tên riêng kiểm tra riêng.
- Credits ghi đúng giọng thật đã dùng (giọng tổng hợp thư viện Muse, không ghi là giọng clone của chủ kênh nếu không phải).

### 8.2. Phụ đề karaoke màu theo nhân vật

- Chia dòng theo **người nói**, **màu cố định theo nhân vật** (gán theo tên nhân vật, một nhân vật một màu xuyên tập/loạt, ghi mã `G-` + màu hex trong diagram/hồ sơ), **karaoke khớp giọng** (không đóng băng karaoke), nền/viền tối đọc rõ, **đủ dấu tiếng Việt** (kiểm tra font trên khung mẫu trước khi dựng toàn bộ), không đè tiêu đề/watermark/ticker.
- Kiểm tra hệ màu trên khung mẫu trước khi dựng final; trích khung đầu/giữa/cao trào/cuối/credits kiểm người nói/màu/cắt khung.

### 8.3. Nhạc gốc 10–15%, loudness −14 LUFS

- **Nhạc gốc tự soạn duy nhất**, không dùng nhạc của người khác; credits ghi đúng **"Nhạc gốc tự soạn"**; giữ bằng chứng bản quyền (file gốc + SHA-256) để người khác không clone/đăng ký/claim; khi đăng ký phân phối khai trung thực nguồn gốc thuật toán, không khai là người sáng tác tay.
- Mức nhạc **10–15% đo trong bản trộn thật** (không hạ hai lần đến mức không nghe thấy, không to át thoại), cao trào nhích nhẹ.
- **Độ lớn tổng khoảng −14 LUFS** (dải chấp nhận −14 đến −15,5 LUFS), đỉnh ≤ −1; **đo loudness sau dựng trên file thật**, ghi số đo vào hồ sơ QC.

### 8.4. Watermark trôi liên tục + ticker đầu/giữa/cuối

- **Watermark tên kênh trôi liên tục** trên đường trôi mượt (không đứng im rồi nhảy, không gây chóng mặt, không che phụ đề) suốt video dài.
- **Ticker chữ chạy mời đăng ký** chạy phải→trái ở **đầu/giữa/cuối** video dài, tốc độ vừa, không đè phụ đề; lời mời "ướt át" — duyên dáng, gợi tò mò, người lớn nhưng không thô, biến tấu theo từng truyện/nhân vật, đúng tên kênh/ngôn ngữ đã hỏi ở mục 1.1.
- **Không overlay AI:** cấm chữ "Minh họa do AI vẽ" / "AI illustration" (mọi biến thể) trên khung hình ở mọi bản dài, Shorts, test và final; quy trình dựng **mặc định tắt** overlay này (`ai_caption_overlay = false` hoặc tương đương), không bật lại trừ khi chủ kênh yêu cầu rõ. Khai AI trong **mô tả video + màn cuối (credits)**, chọn `Altered content = Yes` khi đăng.
- Màn cuối credits: thẻ hai cột tĩnh chuyên nghiệp — tên kênh trên cùng, tiêu đề đủ dấu, vạch vàng, nhãn vai chữ hoa nhỏ mờ + tên trắng, "Nhạc gốc tự soạn", hộp CTA đăng ký, dòng © kênh, hình truyện nhận diện được và không bị cắt mép; ghi nguồn đọc thật + tên công cụ AI + giọng thật đã dùng; tên hiển thị nhà sản xuất phải chủ kênh xác nhận, không tự suy từ tên GitHub.

---

## 9. Cổng DG4 + QC hai vòng độc lập (bắt buộc trước khi giao)

**Hai vòng QC độc lập, không tự viết tự duyệt, không giao trước khi đạt:**

- **Vòng 1 — kịch bản/logic/lặp/chiều sâu:** mạch truyện, logic nhân quả, lặp ý/lặp câu, chiều sâu 56–72 cảnh, đối thoại ≥3 lượt ở cảnh quan trọng, không giảng giữa truyện, không đạo lý cuối cảnh, không báo trước kết cục, hook có tiếng giây đầu, thoại người thật có nguồn, không ngày tháng/sự kiện không nguồn.
- **Vòng 2 — hình–thoại khớp từng cảnh + âm thanh:** đối chiếu bảng cảnh/thoại với hình thật từng cảnh (đúng nhân vật nói có mặt, đúng ngữ cảnh), nhạc 10–15% + loudness đo thật, nghe diễn xuất toàn bộ thoại (kiểm tra mù nhân vật/cảm xúc), phụ đề karaoke/màu/dấu, watermark/ticker, không overlay AI.

Trong vòng 2, ba lớp kiểm tra hình bắt buộc từng cảnh:

### 9.1. QC khuôn mặt/cảnh (từng cảnh)

- [ ] Mặt khớp bảng tham chiếu (chính diện/3/4/nghiêng, gồm khuôn mặt chủ kênh tự thêm nếu đã duyệt), không trẻ/già đi
- [ ] Tóc/râu nguyên kiểu, màu, độ rậm; không mọc/mất râu giữa cảnh
- [ ] Trang phục + phụ kiện đủ, đúng vị trí đeo/tay cầm, đúng màu nhận diện
- [ ] Không trùng mặt nhân vật khác; quần chúng không sao chép mặt nhân vật chính
- [ ] Tay/ngón/chi không thừa, mặt không méo khi quay đầu, mắt không lệch
- [ ] Bối cảnh/đạo cụ/ánh sáng khớp thẻ bối cảnh + cảnh kề; đếm đạo cụ/nhân vật đúng số
- [ ] Khung đầu khớp khung cuối cảnh trước (nối tiếp); tư thế cuối nối được cảnh sau
- [ ] Đầu clip không khựng/biến dạng (đã cắt 0,8–2s nếu có); nối không đóng băng ≥0,4s
- [ ] Không chữ/logo/watermark lạ; không overlay "Minh họa do AI vẽ"
- [ ] Xem tắt tiếng đọc được hành động/biểu cảm; xem có tiếng 1× trên điện thoại đạt

### 9.2. QC mặt xa–gần, 3D người thật sắc nét

- Trích khung **đầu/giữa/cuối từng cảnh** đặt cạnh bảng tham chiếu; kiểm tra ở **cả cảnh xa (toàn thân/nhóm) lẫn cảnh gần (cận mặt)**: cùng một cấu trúc mặt ở mọi cự ly — mặt không đổi người khi máy đẩy vào, không mờ/nhòe thành mặt khác ở cảnh xa, không méo/biến dạng khi quay đầu ở cảnh gần.
- Chuẩn hình **3D người thật sắc nét** (semi-realistic donghua, ánh sáng điện ảnh): da/tóc/mắt rõ nét ở 100%, không búp bê nhựa, không mờ sương, không hạt vỡ; final kiểm tra **độ nét khung hình ở 100%**, bitrate đủ cho cảnh tối (mục 10).
- Nhân vật phụ ở xa không được thành bản sao mặt nhân vật chính; đếm nhân vật/đạo cụ ở cảnh xa đối chiếu sổ/diagram.

### 9.3. QC liên tục (từng cảnh, đối chiếu ba sổ + diagram + bảng tra cảnh)

- [ ] Trang phục đúng mã phiên bản tại mốc truyện; bẩn/rách/vá đúng vị trí và giai đoạn
- [ ] Vật phẩm hiện diện đúng sổ: đủ món phải có, không món đã mất/chưa xuất hiện; tay cầm/vị trí cất đúng
- [ ] Thương tích đúng bên, đúng vị trí, đúng giai đoạn (máu/băng/vết đỏ/sẹo); áo rách trùng vị trí thương
- [ ] Tuổi/diện mạo đúng mốc thời gian truyện; hồi tưởng không rò vật phẩm/sẹo tương lai, dấu hiệu hồi tưởng đúng bộ chuẩn, khung trở về hiện tại khớp khung trước hồi tưởng
- [ ] So với cảnh kề cùng mốc: không tự đổi đồ, tự lành, tự mất/thêm đạo cụ giữa hai cảnh nối tiếp
- [ ] Mọi thay đổi trạng thái đều có cảnh/sự kiện `SK-` gây ra hoặc khoảng thời gian truyện hợp lý ghi trong sổ
- [ ] Diagram khớp sổ; lệch ghi mã thực thể (ví dụ `VP-01 sai tay cầm C-14`) trong báo cáo QC để truy vết

Ghi kết quả từng cảnh: **đạt / lệch ở đâu / sửa thế nào / số lần tạo lại**. QC kiểm tra trên **dữ liệu dựng thật** (thứ tự cảnh/thoại trong bản dựng), không chỉ kịch bản giấy — đặc biệt đoạn cuối truyện; sau mọi hoán đổi cảnh phải kiểm tra lại khớp hình–thoại. Lô đạt 100% mới sang lô sau; chưa đạt = chưa ghép final, chưa giao.

---

## 10. Cổng DG5–DG7 — Test thấp trước, final Full HD, Shorts, thumbnail

### 10.1. DG5 ghép test + DG6 chủ kênh duyệt test

- Xuất **bản test cấu hình thấp đầy đủ** (hòa cảnh 0,35s/hòa âm, giọng ghim + thẻ diễn xuất, phụ đề karaoke, nhạc gốc 10–15%, watermark trôi, ticker; không overlay AI) để chủ kênh duyệt mạch truyện, mặt/trạng thái liên tục, giọng, nối cảnh, hồi tưởng, đồng bộ phụ đề — tránh dựng final đắt đỏ nhiều vòng sửa.
- **Chủ kênh duyệt test mới dựng final.** Chưa duyệt: sửa theo góp ý, quay lại cổng bị ảnh hưởng (kịch bản/prompt/cảnh), QC lại phần sửa + nối kề.

### 10.2. DG7 final Full HD (vidkit/ffmpeg ghi thật)

- Final video dài **Full HD 1920×1080, 30fps**, dựng **một lần render** chất lượng cao (CRF 15–17, preset medium trở lên, mục tiêu 4–8 Mbps) bằng **vidkit**; nếu vidkit không có trong môi trường thì dùng **ffmpeg tương đương và ghi rõ thật** trong hồ sơ (không ghi vidkit khi thực tế dùng ffmpeg). Tài liệu phải khớp video thật, đo từ file thật.
- Trước khi giao: trích khung đầu/giữa/cao trào/cuối/credits kiểm người nói/màu phụ đề/cắt khung/độ nét 100%; **quét giải mã toàn file**; đo và ghi thông số thật (thời lượng, độ phân giải, fps, bitrate, loudness LUFS/đỉnh) + SHA-256.

### 10.3. Shorts sau khi bản dài duyệt

- Shorts phễu **bắt buộc kèm video dài nhưng chỉ làm sau khi bản dài được duyệt** (bản dài sửa nhiều vòng, Shorts làm sớm sẽ lệch bản cuối). Lấy hook/điểm sáng từ bản đã duyệt: **1–3 clip dọc 1080×1920, Story Narrative Trailer 60–90s**, CTA về video dài + đăng ký, mô tả/bình luận ghim + liên kết "related video" tới video dài (video dài đăng trước mới gắn được).

### 10.4. Thumbnail riêng ngang/dọc

- Thumbnail là **bước quy trình riêng**, làm khi bản dài đã duyệt: video dài **1280×720** và Shorts **1080×1920 thiết kế riêng cho từng khổ, không cắt từ nhau** (cắt ngang thành dọc làm mất hình/chữ).
- Nhãn loạt nổi bật (ví dụ đỏ "NGHÌN LẺ MỘT ĐÊM") nhận diện bộ sưu tập trong nháy mắt + tiêu đề lớn + câu móc; nhân vật không bị cắt; đọc rõ khi thu nhỏ. Giao trọn gói: video + thumbnail + thông tin đăng.

---

## 11. Đóng gói, Drive source gốc, zip VI–EN

### 11.1. Tổ chức thư mục tập + zip VI–EN

- Sau mỗi bộ xong, **zip cả bản tiếng Việt và tiếng Anh** (video dài, Shorts, thumbnail, tài liệu đăng; chỉ bản duyệt cuối). Gửi file lẻ cũng phải tổ chức rõ, không lộn xộn: **một thư mục mỗi tập mỗi ngày**, chia video dài VI / dài EN / Shorts VI / Shorts EN / thumbnail / mô tả–tài liệu / nhạc / ảnh minh họa gốc; tên file bắt đầu bằng số tập, ngôn ngữ, loại (ví dụ `03-Aladdin-VI-video-dai.mp4`); kèm **mục lục từng file: độ dài, dung lượng, SHA-256**. Zip theo cùng cấu trúc thư mục.
- Google Drive là kho chính (thư mục riêng tư, không chia sẻ công khai); báo cáo/giao khoảng 08:00 qua Telegram, tệp lớn qua Drive, không tạo loạt link xin phép từng file. GitHub chỉ giữ tài liệu văn bản/script/hồ sơ bản quyền, không giữ video/ảnh lớn.

### 11.2. Source gốc Drive `09-Source-goc` đầy đủ + SHA (bắt buộc)

Gửi Drive = gửi **toàn bộ source gốc** cùng video final, không chỉ final. Mỗi tập thư mục `09-Source-goc` với 7 thư mục con:

| Thư mục | Nội dung bắt buộc |
|---|---|
| `01-Kich-ban` | Kịch bản VI/EN bản cuối khớp video + thẻ diễn xuất + mốc thời gian truyện |
| `02-Prompt-tham-chieu-so-lien-tuc` | Prompt nguyên văn từng cảnh (CHARACTER/SCENE/STATE LOCK, ACTION/CAMERA, khung đầu/cuối); thẻ nhân vật + bảng tham chiếu nhiều góc đã duyệt (gồm khuôn mặt chủ kênh tự thêm nếu có); thẻ bối cảnh/đạo cụ; ba sổ vật phẩm–trang phục–thương tích + bảng mốc hồi tưởng; `Diagram-tap-XX.md` |
| `03-Anh-clip-canh-goc` | Ảnh/clip cảnh độ phân giải gốc (không bản nén/thu nhỏ), bản đã cắt khựng đầu, khung đầu/cuối nối cảnh |
| `04-Giong` | Giọng từng câu VI/EN (file từng dòng) + bảng gán giọng/thẻ cá tính 05b + thời lượng đo thật |
| `05-Nhac-phu-de` | Nhạc gốc tự soạn (file gốc + thông tin bản quyền/SHA-256); phụ đề VI/EN ASS/SRT karaoke màu theo nhân vật |
| `06-Du-lieu-dung-QC` | Bảng cảnh/timing, thời lượng từng dòng, điểm cắt/hòa cảnh, cấu hình dựng (vidkit/ffmpeg ghi thật, overlay AI tắt), loudness đo thật; báo cáo QC hai vòng + QC liên tục từng cảnh; `Timeline-quan-sat-tap-XX.md` |
| `07-Thumbnail-goc-tai-lieu-dang` | Thumbnail gốc ngang/dọc VI/EN (bản thiết kế gốc); tài liệu đăng VI/EN (tiêu đề, mô tả, thẻ, chương, ghim bình luận, khai AI) |

- Kèm **mục lục SHA-256**: từng file source + final (tên, độ dài nếu có, dung lượng, SHA-256, trạng thái bản duyệt). **Mục thiếu ghi rõ lý do trong mục lục, không bỏ qua im lặng.** Chưa đủ checklist source gốc + mục lục thì chưa coi là giao xong.
- Sau upload: đối chiếu số file/dung lượng trên Drive với mục lục. Video final/test vẫn ở thư mục dài/Shorts như cũ; source gốc không thay final và ngược lại.

---

## 12. Git

Theo [rules/01 §4](../../rules/01_EDITORIAL_RULES.md), mục Git workflow (bản 2026-12-21).

---

## 13. Bảng cổng DG0–DG7 (tóm tắt vận hành)

*`DG` là mã cổng của quy trình donghua, khác `G` (grey area) của Clarify.*

| Cổng | Việc | Điều kiện qua cổng |
|---|---|---|
| DG0 Kịch bản | Hỏi kênh/ngôn ngữ/tên/URL; kịch bản 56–72 cảnh, mốc truyện, thoại + thẻ diễn xuất | QC vòng 1 đạt; không giảng giữa truyện; hook có tiếng giây đầu |
| DG1 Khóa tài sản | Thẻ nhân vật + bảng tham chiếu nhiều góc (gồm khuôn mặt chủ kênh tự thêm) + thẻ bối cảnh/đạo cụ + ba sổ liên tục + diagram + bảng hồi tưởng | Chủ kênh duyệt tạo hình; sổ/diagram phủ kín mọi cảnh |
| DG2 Bảng cảnh | Prompt = CHARACTER + SCENE + STATE LOCK nguyên văn, chỉ thay ACTION/CAMERA; khung đầu/cuối dự kiến | Không cảnh nào thiếu STATE LOCK |
| DG3 Tạo theo lô | Lô 5–8 cảnh song song; khung cuối → khung đầu; post timeline box chat từng hình/clip | Clip thô đủ lô; timeline đủ post theo cảnh/tài sản |
| DG4 QC lô | QC mặt + xa–gần 3D sắc nét + liên tục + nối cảnh; lệch tạo lại ngay trong lô | Lô đạt 100% |
| DG5 Ghép test | Cắt khựng 0,8–2s, hòa 0,35s, giọng/phụ đề/nhạc/watermark/ticker, không overlay AI | Bản test thấp đầy đủ |
| DG6 Duyệt test | Chủ kênh xem test: mạch, mặt/liên tục, giọng, nối, hồi tưởng | Chủ kênh duyệt mới dựng final |
| DG7 Final + đóng gói | Final Full HD 30fps (vidkit/ffmpeg ghi thật), Shorts sau duyệt, thumbnail riêng ngang/dọc, zip VI+EN, Drive source gốc `09-Source-goc` + mục lục SHA-256 | QC khung nét 100%, quét giải mã sạch, loudness ~−14 LUFS đo thật |

Tài sản dùng lại xuyên loạt: thẻ nhân vật, bảng tham chiếu, ba sổ, diagram, dấu hiệu hồi tưởng, bảng gán giọng/màu phụ đề **kế thừa tập sau**, chỉ bổ sung phiên bản mới (`TP-03`, `VP-05`, `TT-02`…).

---

## 14. Checklist giao tập (đánh dấu từng dòng trước khi báo xong)

- [ ] Kênh/ngôn ngữ/tên/URL đã hỏi và ghi hồ sơ; CTA/watermark/mô tả đúng kênh
- [ ] Kịch bản 56–72 cảnh, QC vòng 1 đạt, thẻ diễn xuất đủ từng dòng
- [ ] Thẻ nhân vật + bảng tham chiếu nhiều góc đã duyệt (khuôn mặt chủ kênh tự thêm ghi nguồn nếu có)
- [ ] Ba sổ vật phẩm/trang phục/thương tích + mốc hồi tưởng + diagram khớp nhau, phủ kín mọi cảnh
- [ ] Prompt nguyên văn đủ CHARACTER/SCENE/STATE LOCK; tạo lô song song; timeline box chat đủ post
- [ ] Cắt khựng 0,8–2s đầu, hòa cảnh 0,35s, không đóng băng ≥0,4s, hướng chuyển động liên tục
- [ ] QC vòng 2 đạt: mặt từng cảnh, xa–gần 3D người thật sắc nét 100%, liên tục, hình–thoại khớp
- [ ] Giọng ghim + diễn xuất nghe đạt; karaoke màu theo nhân vật khớp giọng, đủ dấu
- [ ] Nhạc gốc 10–15% đo thật, loudness ~−14 LUFS, đỉnh ≤−1, credits "Nhạc gốc tự soạn" + khai AI
- [ ] Watermark trôi liên tục; ticker đầu/giữa/cuối; không overlay "Minh họa do AI vẽ" trên khung
- [ ] Test thấp chủ kênh duyệt trước final; final Full HD 1920×1080 30fps, vidkit/ffmpeg ghi thật, quét giải mã sạch
- [ ] Shorts làm sau bản dài duyệt; thumbnail ngang 1280×720 + dọc 1080×1920 thiết kế riêng
- [ ] Zip VI+EN đúng cấu trúc; Drive đủ `09-Source-goc` 7 mục + mục lục SHA-256 đối chiếu sau upload
- [ ] Thay đổi Rule/tài liệu đi đúng Git workflow ở rules/01 §4
