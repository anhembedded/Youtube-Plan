# CHARACTER LOCK + WARDROBE LOCK — Donghua 3D AMN-16

Mỗi nhân vật của một tập 3D có **một thẻ khóa** duy nhất, dùng nguyên văn trong
mọi prompt tạo clip (kể cả prompt gửi AI khác) và làm chuẩn đối chiếu QC.
Đổi thẻ giữa tập = lỗi, trừ khi truyện có nguyên nhân rõ và ghi vào sổ liên tục.

## Mẫu thẻ khóa (điền cho từng nhân vật, từng tập)

```text
CHARACTER LOCK — <tên nhân vật> (<tập>):
- Tuổi/dáng: <khoảng tuổi, chiều cao tương đối, vóc dáng, vai, tỷ lệ cơ thể>
- Mặt: <hình mặt, mắt, mày, mũi, miệng, râu/tóc, dấu hiệu nhận diện>
- Tóc: <màu, kiểu, cách buộc/che>
- Biểu cảm nền: <tính cách hiện trên mặt khi không thoại>
- Cấm: đổi mặt, trẻ/già đi, béo/gầy đi, nhân bản mặt sang nhân vật khác,
  thêm/bớt người giữa chừng, người biến mất, thêm tay/chân, méo mặt.

WARDROBE LOCK — <tên nhân vật>:
- Bộ chuẩn 1 (<vai trò/bối cảnh>): <áo, màu, khăn/mũ, đai, giày, phụ kiện,
  vị trí đeo/cầm vũ khí/đạo cụ>
- Bộ chuẩn 2 (chỉ khi truyện bắt buộc đổi, vd cải trang): <chỉ liệt kê phần
  thay; mặt/râu/tóc/tuổi/dáng giữ nguyên 100% như bộ 1>
- Cấm: lúc mặc áo này lúc mặc áo khác, đổi màu áo/khăn/đai, đổi phụ kiện
  giữa các cảnh cùng bối cảnh.
```

## Quy tắc áp dụng

1. Gửi kèm ảnh/clip tham chiếu (multi-angle sheet nếu có) cùng thẻ khóa trong
   mọi lần tạo clip; prompt phải nói rõ “giữ nguyên 100% như tham chiếu,
   không giữ được thì dừng và báo, không tự thay người khác”.
2. Một nhân vật = một mặt, một dáng, một bộ trang phục cho mỗi bối cảnh.
   Cải trang chỉ đổi trang phục, không đổi người.
3. Clip mới lệch mặt/dáng/trang phục so với thẻ = loại, không vá bằng phụ đề,
   không ghép vào bản dựng.
4. Ngoại lệ chỉ do chủ kênh chốt bằng lời rõ ràng cho một đoạn cụ thể
   (vd Ali Baba V7: giữ đoạn thủ lĩnh thương nhân/dự tiệc như nguồn, không tạo
   CHIEF-02) và phải ghi vào hồ sơ tập + sổ liên tục để QC không báo lại
   thành lỗi mới, đồng thời không lấy ngoại lệ làm chuẩn cho cảnh khác.
5. Giọng cũng khóa theo nhân vật (một nhân vật một giọng toàn tập) — xem
   `Rule-chong-de-tieng-lip-sync.md` và sổ liên tục (file 02).

---

## Ví dụ đã chốt: thủ lĩnh cướp (Ali Baba Donghua 3D V7)

# FORM CHUẨN — THỦ LĨNH CƯỚP (CHARACTER LOCK)

## Nhận diện cố định
- Nam khoảng 35–40 tuổi, mặt góc cạnh, mắt sâu sắc, mày rậm, mũi thẳng, râu quai nón ngắn đen, tóc đen dài buộc gọn dưới khăn.
- Vóc dáng cao, vai rộng, săn chắc; không béo, không gầy, không đổi chiều cao/tỷ lệ cơ thể giữa các cảnh.
- Biểu cảm nền: dữ, uy quyền, tính toán; khi cải trang vẫn giữ ánh mắt nguy hiểm.

## Trang phục chuẩn 1 — thủ lĩnh cướp
- Khăn đen quấn đầu, áo đen dài, đai/vạt chéo đỏ sẫm, thắt lưng tối màu.
- Không đổi màu áo, khăn, đai, vũ khí hay phụ kiện.

## Trang phục chuẩn 2 — cải trang thương nhân
- Chỉ đổi sang áo thương nhân giàu có màu nâu/đỏ sẫm, khăn thương nhân và đai vải; giữ nguyên mặt, râu, tóc, tuổi, chiều cao, vai và vóc dáng như form thủ lĩnh.
- Cấm biến thành người khác, béo/gầy đi, trẻ/già đi, đổi râu/tóc.

## Cấm tuyệt đối
- Đổi mặt, nhân bản mặt sang nhân vật khác, thêm/bớt người giữa chừng, người biến mất, thêm tay/chân, méo mặt.
- 2D/anime/cartoon/cel-shading/2.5D.
- Chữ/subtitle/logo/watermark trên hình; thoại/nhạc trong clip nguồn.

## Tham chiếu bắt buộc gửi kèm prompt
- Clip CHIEF-01 thủ lĩnh hô “Vừng ơi mở ra” làm chuẩn mặt/dáng/trang phục cướp.
- Ảnh QC thủ lĩnh v12 và ảnh đoạn tiệc hiện tại để AI biết cảnh cần thay.
- Mọi clip mới phải đối chiếu form này trước khi ghép; lệch mặt/dáng là loại, không vá bằng phụ đề.

---

# BẢNG PHỐI THỦ LĨNH CƯỚP — đối chiếu từ hình gốc v10/v12

| Đoạn | Mặt/dáng gốc | Trang phục gốc | Lệch cần sửa |
|---|---|---|---|
| Thủ lĩnh trước vách đá, hô mở cửa (v10 khoảng 2:05) | Nam trung niên, mặt dài góc cạnh, râu cằm/quai nón ngắn đen, tóc đen dưới khăn, vai rộng săn chắc | Khăn đen quấn đầu, áo đen dài, vạt/đai chéo đỏ sẫm | Đây là form chuẩn gốc |
| CHIEF-01 clip mới | Cùng mặt/râu/dáng như form gốc | Khăn đen, áo đen, đai đỏ sẫm | Đạt, giữ nguyên |
| Thủ lĩnh cải trang thương nhân/dự tiệc (v12 khoảng 12:00–12:50) | Mặt và dáng thay đổi, trông như người khác | Áo thương nhân nâu/xám, khăn khác | Lệch: phải giữ mặt/râu/dáng form gốc, chỉ đổi áo thương nhân |
| Thủ lĩnh bỏ chạy sau khi kế hoạch lộ | Đối chiếu form gốc | Áo đen/đai đỏ nếu là cảnh cướp | Lệch nếu đổi áo/mặt/dáng |

## Form chuẩn chốt từ hình gốc
- Mặt: dài, góc cạnh; mắt sâu; mày rậm; mũi thẳng; râu cằm/quai nón ngắn đen.
- Tóc: đen, buộc gọn dưới khăn đen.
- Dáng: cao, vai rộng, săn chắc; không béo/gầy đi.
- Áo cướp: đen dài + vạt/đai chéo đỏ sẫm + khăn đen.
- Áo thương nhân: chỉ thay áo/khăn/đai thương nhân, không thay mặt/râu/dáng.
