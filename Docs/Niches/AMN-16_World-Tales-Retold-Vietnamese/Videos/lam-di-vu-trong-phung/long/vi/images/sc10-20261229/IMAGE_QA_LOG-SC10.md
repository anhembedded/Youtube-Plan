# IMAGE QA LOG — SC-10 Tiếp đãi mặn mà hơn nữa (2026-12-29)

> Phạm vi: 149 nhịp = 71 ảnh gen (12 MASTER_KF 2048×1152 + 30 NEW_IMG + 29 EDIT_FROM_KF 1920×1080) + 72 VIDKIT_REFRAME + 6 HOLD (0 gen). Đối chiếu `subframes/SC10-12.md` mục SC-10, `05/06` mục SC-10, anchors README, rules/image-producer.md.
> Huyền ref-08 20–21 thách thức (identity only), má/mày/mắt tự nhiên; Kim vét xám không ria/kính, Tân vét trắng nhẫn kim cương tay trái theo brief hiện hành. **Caveat khóa cũ chưa chốt: Kim trắng / Tân đen (chat) ngược brief hiện hành — bộ này theo brief, owner chốt lại nếu đổi.**
> **Độc lập giảm:** cùng section gen + QA (image-qa skill) — QA nội bộ, **chờ owner duyệt**, không phải owner duyệt. Minor giữ, Major gen lại Intent-Lock không đính ảnh lỗi. Không sửa 05/06, không commit/push.

## Kết quả

- Trước regen: PASS 47 · Minor 21 · Major 3 · Critical 0 (Major: KF02b, KF06b, KF07h).
- Sau regen v2: **PASS 49 · Minor 22 · Major 0 · Critical 0**. Take v2: `SC10-KF02b-v2.png`, `SC10-KF06b-v2.png`, `SC10-KF07h-v2.png` (file v1 giữ trên đĩa ngoài take đề xuất).

| # | Frame / take đề xuất | Tầng | Verdict | Outfit/bối cảnh + bằng chứng | md5 |
|---:|---|---|---|---|---|
| 1 | `SC10-KF01a` `SC10-KF01a.png` | MASTER_KF | Minor | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót; Tân cạnh ô tô bóng loáng — Kim xa/nhỏ, tam giác đọc được nhờ xe+Tân+Huyền | `0d960ea2bd14` |
| 2 | `SC10-KF01b` `SC10-KF01b.png` | EDIT_FROM_KF | PASS | Ly rượu tiệc cưới cạn đặt bừa trên bàn gỗ; ngoài cổng bóng mũi ô tô cổ 1930 — đạt brief, tay/mặt/outfit/anti-stage đọc được | `df01149ea23c` |
| 3 | `SC10-KF01d` `SC10-KF01d.png` | NEW_IMG | PASS | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót; Kim kéo nhẹ tay vợ — đạt brief, tay/mặt/outfit/anti-stage đọc được | `7462c32d43ce` |
| 4 | `SC10-KF01f` `SC10-KF01f.png` | EDIT_FROM_KF | PASS | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót — đạt brief, tay/mặt/outfit/anti-stage đọc được | `4ea374472c75` |
| 5 | `SC10-KF01h` `SC10-KF01h.png` | NEW_IMG | Minor | Vét trắng phẳng, sơ mi cổ mềm, nhẫn kim cương ngón út **tay trái**, tựa ô tô cổ bóng loáng — Tân hơi bảnh/lean catalog nhẹ | `776edc1f83fb` |
| 6 | `SC10-KF01j` `SC10-KF01j.png` | NEW_IMG | PASS | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót; Kim cười khoa tay — đạt brief, tay/mặt/outfit/anti-stage đọc được | `44b070e7fc3d` |
| 7 | `SC10-KF01m` `SC10-KF01m.png` | EDIT_FROM_KF | PASS | Vét xám, cà vạt lụa, mũ phớt cầm tay — đạt brief, tay/mặt/outfit/anti-stage đọc được | `3b60b5fff2ac` |
| 8 | `SC10-KF01p` `SC10-KF01p.png` | NEW_IMG | PASS | Vét trắng phẳng, cổ sơ mi chỉn chu, **nhẫn kim cương tay trái** — đạt brief, tay/mặt/outfit/anti-stage đọc được | `afcfbdf7bec0` |
| 9 | `SC10-KF01s` `SC10-KF01s.png` | EDIT_FROM_KF | Minor | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót — cằm/mắt ngước hơi thách thức pose | `5b3ea6e87c98` |
| 10 | `SC10-KF02a` `SC10-KF02a.png` | MASTER_KF | PASS | Kim vỗ vai Tân; Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót — đạt brief, tay/mặt/outfit/anti-stage đọc được | `cae81abd6d91` |
| 11 | `SC10-KF02b` `SC10-KF02b-v2.png` | EDIT_FROM_KF | PASS | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót; Tân vét trắng — Major DEF-7 trùng bố cục KF02a → v2 đảo góc từ phía Huyền, Fix+Intent đạt | `5ef640d242e3` |
| 12 | `SC10-KF02d` `SC10-KF02d.png` | NEW_IMG | PASS | Kim đếm ngón tay hào hứng; Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gó — đạt brief, tay/mặt/outfit/anti-stage đọc được | `f6426cfcae62` |
| 13 | `SC10-KF02f` `SC10-KF02f.png` | EDIT_FROM_KF | Minor | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót — xe trắng BG hơi hiện đại, cằm ngước | `f4eee5e9859a` |
| 14 | `SC10-KF03a` `SC10-KF03a.png` | MASTER_KF | PASS | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót ngồi sau gió bay tóc — đạt brief, tay/mặt/outfit/anti-stage đọc được | `f9c90146af6b` |
| 15 | `SC10-KF03b` `SC10-KF03b.png` | NEW_IMG | PASS | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót tóc bay gió — đạt brief, tay/mặt/outfit/anti-stage đọc được | `96ae9f81ed89` |
| 16 | `SC10-KF03d` `SC10-KF03d.png` | EDIT_FROM_KF | PASS | Tay áo dài lụa tím than ôm eo + quần trắng; tay áo vét trắng **nhẫn kim cương ngón út tay trái**; tách chè sen sứ trắng — đạt brief, tay/mặt/outfit/anti-stage đọc được | `1a79d5da8feb` |
| 17 | `SC10-KF03f` `SC10-KF03f.png` | NEW_IMG | PASS | Huyền **áo cánh lụa kem kín cổ + quần lụa đen** (identity ONLY — CẤM copy áo dài anchor), tóc xõa gọn, son nhạt tối giản; mâm cơm  — đạt brief, tay/mặt/outfit/anti-stage đọc được | `02b66d41d696` |
| 18 | `SC10-KF03h` `SC10-KF03h.png` | NEW_IMG | PASS | Huyền **áo cánh ngủ lụa kem ngà kín cổ + quần ngủ lụa đen** (identity ONLY — CẤM copy áo dài anchor), tóc đen dài xõa hơi rối, mặt — đạt brief, tay/mặt/outfit/anti-stage đọc được | `11be6af0f8d5` |
| 19 | `SC10-KF03i` `SC10-KF03i.png` | EDIT_FROM_KF | PASS | Huyền **áo cánh ngủ lụa kem ngà kín cổ + quần ngủ lụa đen** (identity ONLY — CẤM copy áo dài anchor), tóc đen dài xõa hơi rối, mặt — đạt brief, tay/mặt/outfit/anti-stage đọc được | `d904fea2bd1f` |
| 20 | `SC10-KF03l` `SC10-KF03l.png` | EDIT_FROM_KF | Minor | Đồng hồ quả lắc cổ xa qua khe cửa; chăn màn phòng ngủ — đồng hồ rất xa (không số đọc được) | `86950abb506a` |
| 21 | `SC10-KF03n` `SC10-KF03n.png` | NEW_IMG | PASS | Huyền **áo cánh ngủ lụa kem ngà kín cổ + quần ngủ lụa đen** (identity ONLY — CẤM copy áo dài anchor), tóc đen dài xõa hơi rối, mặt — đạt brief, tay/mặt/outfit/anti-stage đọc được | `a5e89ab4eae6` |
| 22 | `SC10-KF04a` `SC10-KF04a.png` | MASTER_KF | PASS | Huyền **áo cánh ngủ lụa kem ngà kín cổ + quần ngủ lụa đen** (identity ONLY — CẤM copy áo dài anchor), tóc đen dài xõa hơi rối, mặt — đạt brief, tay/mặt/outfit/anti-stage đọc được | `7658fb34f912` |
| 23 | `SC10-KF04b` `SC10-KF04b.png` | NEW_IMG | PASS | Phòng ngủ/thay đồ nhà Kim, rèm vải sáng lay gió, tủ gương gỗ lớn mở hé — đạt brief, tay/mặt/outfit/anti-stage đọc được | `4da42c4a3a2f` |
| 24 | `SC10-KF04c` `SC10-KF04c.png` | EDIT_FROM_KF | PASS | Huyền **áo cánh ngủ lụa kem ngà kín cổ + quần ngủ lụa đen** (identity ONLY — CẤM copy áo dài anchor), tóc đen dài xõa hơi rối, mặt — đạt brief, tay/mặt/outfit/anti-stage đọc được | `6d0aaec7d095` |
| 25 | `SC10-KF04e` `SC10-KF04e.png` | NEW_IMG | Minor | Huyền **áo cánh ngủ lụa kem ngà kín cổ + quần ngủ lụa đen** (identity ONLY — CẤM copy áo dài anchor), tóc đen dài xõa hơi rối, mặt — mặt gương hơi frontal | `6eacdcf141f9` |
| 26 | `SC10-KF04g` `SC10-KF04g.png` | EDIT_FROM_KF | PASS | Huyền **áo cánh ngủ lụa kem ngà kín cổ + quần ngủ lụa đen** (identity ONLY — CẤM copy áo dài anchor), tóc đen dài xõa hơi rối, mặt — đạt brief, tay/mặt/outfit/anti-stage đọc được | `bea891d8d79e` |
| 27 | `SC10-KF05a` `SC10-KF05a.png` | MASTER_KF | Minor | Huyền **áo cánh ngủ lụa kem ngà kín cổ + quần ngủ lụa đen** (identity ONLY — CẤM copy áo dài anchor), tóc đen dài xõa hơi rối, mặt — Tân đã vào trong phòng hơn ngưỡng cửa | `29f71b5ec378` |
| 28 | `SC10-KF05c` `SC10-KF05c.png` | EDIT_FROM_KF | PASS | Tân vét trắng giữ chặt mũ phớt; Huyền áo dài lụa tím than khoác kín trên vai — đạt brief, tay/mặt/outfit/anti-stage đọc được | `a7d5450d68d3` |
| 29 | `SC10-KF05e` `SC10-KF05e.png` | NEW_IMG | PASS | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót (đã mặc gọn lên người, cổ — đạt brief, tay/mặt/outfit/anti-stage đọc được | `f9b7f12a1ac5` |
| 30 | `SC10-KF06a` `SC10-KF06a.png` | MASTER_KF | PASS | Tân cầm mũ lùi cửa; Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót khoác — đạt brief, tay/mặt/outfit/anti-stage đọc được | `5334e643f24b` |
| 31 | `SC10-KF06b` `SC10-KF06b-v2.png` | EDIT_FROM_KF | Minor | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót — Major DEF-1/8 mặt trẻ doll má hồng → v2 mặt trưởng thành ref-08 tay khung cửa, còn Minor mặt nhỏ | `cc2f5dae8407` |
| 32 | `SC10-KF06d` `SC10-KF06d.png` | NEW_IMG | PASS | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót; phòng khách ghế salon tr — đạt brief, tay/mặt/outfit/anti-stage đọc được | `29b12e610065` |
| 33 | `SC10-KF06g` `SC10-KF06g.png` | EDIT_FROM_KF | Minor | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót — Huyền rất nhỏ bên rèm | `10af99e05c0e` |
| 34 | `SC10-KF07a` `SC10-KF07a.png` | MASTER_KF | Minor | Huyền **áo cánh lụa kem kín cổ + quần lụa đen** (identity ONLY — CẤM copy áo dài anchor), tóc xõa gọn, son nhạt tối giản cầm đũa d — đũa dừng chưa rõ, hai người cùng phía bàn | `07d3b24f6c7c` |
| 35 | `SC10-KF07c` `SC10-KF07c.png` | NEW_IMG | PASS | Kim xắn tay cầm đũa khoa tay; Huyền **áo cánh lụa kem kín cổ + quần lụa đen** (identity ONLY — CẤM copy áo dài anchor), tóc xõa gọ — đạt brief, tay/mặt/outfit/anti-stage đọc được | `7b78b54fe2ae` |
| 36 | `SC10-KF07f` `SC10-KF07f.png` | EDIT_FROM_KF | PASS | Kim sơ mi trắng ở nhà xắn tay, mâm cơm tối — đạt brief, tay/mặt/outfit/anti-stage đọc được | `ea6fab4130a4` |
| 37 | `SC10-KF07h` `SC10-KF07h-v2.png` | NEW_IMG | PASS | Huyền **áo cánh lụa kem kín cổ + quần lụa đen** (identity ONLY — CẤM copy áo dài anchor), tóc xõa gọn, son nhạt tối giản cầm bát c — Major DEF-7 trùng KF08a → v2 profile trái đũa dừng trên bát, Fix+Intent đạt | `84b76738be18` |
| 38 | `SC10-KF07k` `SC10-KF07k.png` | EDIT_FROM_KF | Minor | Huyền **áo cánh lụa kem kín cổ + quần lụa đen** (identity ONLY — CẤM copy áo dài anchor), tóc xõa gọn, son nhạt tối giản; Kim sơ m — bố cục gần KF07a | `1e5474ed5cd7` |
| 39 | `SC10-KF08a` `SC10-KF08a.png` | MASTER_KF | PASS | Huyền **áo cánh lụa kem kín cổ + quần lụa đen** (identity ONLY — CẤM copy áo dài anchor), tóc xõa gọn, son nhạt tối giản cầm bát c — đạt brief, tay/mặt/outfit/anti-stage đọc được | `32594c66a772` |
| 40 | `SC10-KF08e` `SC10-KF08e.png` | EDIT_FROM_KF | PASS | Kim sơ mi trắng ở nhà xắn tay, đặt đũa xuống bát cơm tối — đạt brief, tay/mặt/outfit/anti-stage đọc được | `296c8a376b88` |
| 41 | `SC10-KF08f` `SC10-KF08f.png` | NEW_IMG | PASS | Cánh cửa gỗ phòng khách hé rộng, bộ salon trống sẵn sàng — đạt brief, tay/mặt/outfit/anti-stage đọc được | `da9b182bd4da` |
| 42 | `SC10-KF08h` `SC10-KF08h.png` | NEW_IMG | PASS | Bộ salon sang, khay rượu pha lê, rèm cửa phòng khách — đạt brief, tay/mặt/outfit/anti-stage đọc được | `a98801eeffe9` |
| 43 | `SC10-KF08j` `SC10-KF08j.png` | EDIT_FROM_KF | PASS | Huyền **áo cánh lụa kem kín cổ + quần lụa đen** (identity ONLY — CẤM copy áo dài anchor), tóc xõa gọn, son nhạt tối giản (flashbac — đạt brief, tay/mặt/outfit/anti-stage đọc được | `6e0ce745839e` |
| 44 | `SC10-KF08l` `SC10-KF08l.png` | NEW_IMG | Minor | Ghế salon gỗ kéo sát bàn trà phòng khách; Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son  — ghế nhấc 2 chân khi kéo | `a0f2aab9023d` |
| 45 | `SC10-KF08n` `SC10-KF08n.png` | EDIT_FROM_KF | Minor | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót — thêm khách nữ mờ BG | `6ddb3378b680` |
| 46 | `SC10-KF08p` `SC10-KF08p.png` | NEW_IMG | PASS | Ô tô cổ 1930 bóng loáng rẽ qua cổng sắt nhà Kim mở sẵn — đạt brief, tay/mặt/outfit/anti-stage đọc được | `76d96ed43b8c` |
| 47 | `SC10-KF08r` `SC10-KF08r.png` | EDIT_FROM_KF | PASS | Tân vét trắng cầm mũ lịch thiệp; Kim vét xám vẫy mời — đạt brief, tay/mặt/outfit/anti-stage đọc được | `f6560b2375ae` |
| 48 | `SC10-KF08t` `SC10-KF08t.png` | NEW_IMG | PASS | Kim chỉnh ve áo vét xám; Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót — đạt brief, tay/mặt/outfit/anti-stage đọc được | `9b2013e015be` |
| 49 | `SC10-KF08w` `SC10-KF08w.png` | EDIT_FROM_KF | PASS | Ly rượu pha lê trên bàn trà gỗ/kính cạnh ghế salon vị khách — đạt brief, tay/mặt/outfit/anti-stage đọc được | `64aa327d8612` |
| 50 | `SC10-KF08y` `SC10-KF08y.png` | NEW_IMG | PASS | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót rót rượu; Tân vét trắng — đạt brief, tay/mặt/outfit/anti-stage đọc được | `62f861a9cb34` |
| 51 | `SC10-KF08aa` `SC10-KF08aa.png` | EDIT_FROM_KF | PASS | Ba chiếc ghế salon nhà Kim quanh bàn trà pha lê; hai ghế sát nhau, một ghế lệch xa — đạt brief, tay/mặt/outfit/anti-stage đọc được | `29c58dda63b8` |
| 52 | `SC10-KF09a` `SC10-KF09a.png` | MASTER_KF | Minor | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót; ly rượu/chè trên bàn — ghế Tân chưa sát như brief | `86b34aefd3e4` |
| 53 | `SC10-KF09b` `SC10-KF09b.png` | NEW_IMG | PASS | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót; chai rượu vang cổ 1930 — đạt brief, tay/mặt/outfit/anti-stage đọc được | `bf4acece9fb1` |
| 54 | `SC10-KF09c` `SC10-KF09c.png` | EDIT_FROM_KF | PASS | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót — đạt brief, tay/mặt/outfit/anti-stage đọc được | `939802bee5af` |
| 55 | `SC10-KF09e` `SC10-KF09e.png` | NEW_IMG | Minor | Chân ghế gỗ phòng khách trượt trên gạch hoa; giày cao gót & giày da bóng — thiếu tay Kim kéo ghế, chỉ chân ghế/giày | `b2edb4b605b3` |
| 56 | `SC10-KF09g` `SC10-KF09g.png` | EDIT_FROM_KF | PASS | Kim cầm ly rượu vang; Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót — đạt brief, tay/mặt/outfit/anti-stage đọc được | `fd7937c09348` |
| 57 | `SC10-KF09h` `SC10-KF09h.png` | NEW_IMG | PASS | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót; hai tách chè trên bàn tr — đạt brief, tay/mặt/outfit/anti-stage đọc được | `92047f51ae0a` |
| 58 | `SC10-KF09k` `SC10-KF09k.png` | NEW_IMG | Minor | Vét trắng phẳng, tựa tay cạnh tách chè lộ **nhẫn kim cương tay trái** — Tân hơi bảnh | `c7a58041a026` |
| 59 | `SC10-KF09l` `SC10-KF09l.png` | EDIT_FROM_KF | Minor | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót — Huyền cúi mắt hơn chăm chú nghe | `cbc74b6a7579` |
| 60 | `SC10-KF09o` `SC10-KF09o.png` | EDIT_FROM_KF | Minor | Vét trắng sang, tay đặt thành ghế lộ **nhẫn kim cương tay trái** — Tân hơi bảnh, nhẫn nhỏ | `43c6be4c63d9` |
| 61 | `SC10-KF09q` `SC10-KF09q.png` | NEW_IMG | PASS | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót; hai tách chè nguội — đạt brief, tay/mặt/outfit/anti-stage đọc được | `6295897f2b28` |
| 62 | `SC10-KF10a` `SC10-KF10a.png` | MASTER_KF | Minor | Tay áo vét trắng **nhẫn kim cương ngón út tay trái**; tay áo dài lụa tím than ôm eo + quần trắng; mũi giày cao gót — nhẫn nằm giữa hai tay, đọc chưa chắc ngón út Tân | `40b33bda1a1b` |
| 63 | `SC10-KF10c` `SC10-KF10c.png` | NEW_IMG | PASS | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót; ô tô cổ ngoài cổng — đạt brief, tay/mặt/outfit/anti-stage đọc được | `1a081b65f934` |
| 64 | `SC10-KF11a` `SC10-KF11a.png` | MASTER_KF | PASS | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót; Tân xoay chìa khóa ô tô; — đạt brief, tay/mặt/outfit/anti-stage đọc được | `667e25583577` |
| 65 | `SC10-KF11b` `SC10-KF11b.png` | EDIT_FROM_KF | Minor | Tay áo vét trắng, **nhẫn kim cương ngón út tay trái**, chìa khóa ô tô cổ — chìa treo gần ngón áp út hơn út | `5e361150f5cf` |
| 66 | `SC10-KF11d` `SC10-KF11d.png` | NEW_IMG | Minor | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót; chai rượu trên bàn — Huyền chống cằm hơi chán | `791860577c63` |
| 67 | `SC10-KF11g` `SC10-KF11g.png` | EDIT_FROM_KF | PASS | Kim khoát tay rộng; Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót — đạt brief, tay/mặt/outfit/anti-stage đọc được | `fe69775a4e6d` |
| 68 | `SC10-KF11i` `SC10-KF11i.png` | NEW_IMG | PASS | Vét trắng, nâng ly rượu vang tay trái lộ **nhẫn kim cương** — đạt brief, tay/mặt/outfit/anti-stage đọc được | `6534aa724bee` |
| 69 | `SC10-KF11l` `SC10-KF11l.png` | EDIT_FROM_KF | PASS | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót — đạt brief, tay/mặt/outfit/anti-stage đọc được | `39cfae821fd7` |
| 70 | `SC10-KF11n` `SC10-KF11n.png` | NEW_IMG | PASS | Kim vét xám đứng khoanh tay/chống hông tự mãn — đạt brief, tay/mặt/outfit/anti-stage đọc được | `24fe95198e02` |
| 71 | `SC10-KF12a` `SC10-KF12a.png` | MASTER_KF | Minor | Huyền áo dài lụa tím than ôm eo + quần trắng (tân thời 1930), tóc đen dài uốn sóng, son đỏ, giày cao gót; ô tô Tân ngoài cổng — ba người qua cửa hơi dàn hàng, bù bằng 3 độ sâu | `290371eb40c9` |

## Hệ thống / caveat

- Outfit theo bối cảnh: trường đua/xe/tiệc/phòng khách = Huyền áo dài lụa tím than ôm eo + quần trắng, tóc sóng, son đỏ, cao gót; bàn ăn nhà = áo cánh lụa kem kín cổ + quần lụa đen, son nhạt; ngủ/sáng chủ nhật trước khi mặc áo dài = áo cánh ngủ kem ngà kín cổ + quần ngủ đen, mặt mộc, kín đáo lưng; Kim xám (trường đua/tiệc) / sơ mi trắng xắn tay (bàn ăn) / áo ngủ quay lưng; Tân trắng + nhẫn tay trái mọi cảnh có mặt.
- Tân hơi bảnh hơn khóa mặt thường ở vài cận (KF01h/09k/09o) = Minor hệ thống, không gen lại hàng loạt. Nhẫn tay trái đọc rõ ở KF03d/11i, mơ hồ ở KF10a/11b.
- Regression gate 3 v2 ghi ở từng dòng; chờ owner duyệt cả bộ + Minor + caveat màu vét Kim/Tân.

## Regen Major — section gen bàn giao QA độc lập (2026-12-29)

> **Trạng thái: REGEN PENDING INDEPENDENT QA — section gen không tự chấm PASS/signoff, chưa owner duyệt, chưa commit/push.** Cách gen: `REGEN_PACKET` rebuild fresh từ brief `subframes/SC10-12.md` mục SC-10 + anchor (`ref-08` Huyền identity only, `kim.png`, `tan.png`) + BP-06 style ref đúng sáng, ≤4 ref/lượt, **không đính ảnh lỗi/flat làm ref**. Intent-Lock: KEEP ý đồ/subtext/eyeline/outfit/ánh sáng brief; CHANGE đúng defect Major ghi ở từng dòng. Bảng take `06` đã trỏ file mới. Bản trung gian ngoài take giữ trên đĩa: `SC10-KF03a-v2.png` (ghế Huyền đọc như ghế trước), `SC10-KF04a-v2.png` (đầu Huyền giữa giường), `SC10-KF08n-v2.png` (tay áo FG đọc như tay thừa), `SC10-KF12a-v2.png` (Huyền ngồi thay vì đứng giữa).

| Frame | Take regen | KEEP (ý đồ brief) | CHANGE (defect Major) | Size | md5 |
|---|---|---|---|---|---|
| `SC10-KF03a` | `SC10-KF03a-v3.png` | Xe phóng phố chiều, Huyền phấn khích nắm tay vịn, Kim cười, Tân lái | Seating: Tân ghế lái trước, ghế phụ trước trống, Huyền+Kim ghế sau sau lưng ghế; wind tóc bay ngược 1 hướng; steering 2 tay trên vô lăng trước ngực | 2048×1152 | `68ca7d6551ef` |
| `SC10-KF02b` | `SC10-KF02b-v3.png` | Tam giác trường đua, Kim vô tâm, Tân khóa mắt Huyền | Anti-stage 3 độ sâu/scale chéo; tay Kim đặt thật trên vai Tân; eyeline Tân–Huyền giao thẳng, Kim nhìn ra sân | 1920×1080 | `863681c45ccb` |
| `SC10-KF03h` | `SC10-KF03h-v2.png` | Phòng ngủ tối lạnh, Kim quay lưng, Huyền mở mắt nhìn trần, khoảng trống giữa | Lying axis: 2 đầu cùng đầu giường, 2 thân song song cùng trục/cùng hướng chân, kín đáo | 1920×1080 | `445b1bb9f196` |
| `SC10-KF04a` | `SC10-KF04a-v3.png` | Master motif cô độc, tay Huyền siết chăn, mắt nhìn trần, Kim quay lưng | Lying: 2 đầu cùng đầu giường phải, thân song song về cùng đầu chân trái, không gối trống/đầu giữa giường | 2048×1152 | `d023fdf105ad` |
| `SC10-KF03b` | `SC10-KF03b-v2.png` | Gió lùa, Huyền bắt mắt Tân trong gương, sợ pha thích | Mirror: 1 gương chiếu hậu gắn stalk, chỉ mắt/nửa mặt trên Tân trong gương; wind tóc bay ngược 1 hướng | 1920×1080 | `9ce4e5dd22a8` |
| `SC10-KF05c` | `SC10-KF05c-v2.png` | Sáng chủ nhật, vệt nắng–gương–cửa, Tân cầm mũ ngoài ngưỡng cúi mắt | Mirror tủ chỉ phản cửa sổ/rèm + vệt vai tím Huyền, không nhân đôi người; Tân đúng 1 lần ở cửa | 1920×1080 | `fe41d82bb386` |
| `SC10-KF08l` | `SC10-KF08l-v2.png` | Tay Kim kéo ghế khách sát bàn trà, Huyền xa mờ chờ | Chair physics: đúng 4 chân, 4 chân chạm gạch, ghế trượt thẳng không nhấc/tilt, vệt xước sàn | 1920×1080 | `f6dc05f53158` |
| `SC10-KF08n` | `SC10-KF08n-v3.png` | Cận mỉm nhẹ sau ly rượu, Kim quay lưng không hay | Duplicate arm: đúng 2 tay Huyền gắn 2 vai, tay phải cầm ly, tay trái ở eo, không tay áo FG thừa | 1920×1080 | `31eefedf267b` |
| `SC10-KF09a` | `SC10-KF09a-v2.png` | Master tiệc salon, Kim hôn má khoe vợ, Tân ghế sát không rời mắt | Sitting: cả 3 ngồi tựa ghế, đùi ngang, gối gập, chân chạm sàn, không đứng/xổm/lơ lửng | 2048×1152 | `14e0e920954a` |
| `SC10-KF12a` | `SC10-KF12a-v3.png` | Trước chuyến Lạng Sơn, 3 ánh mắt lệch, xe ngoài cổng, nắng sân vs râm phòng | Anti-stage: 3 người đứng 3 độ sâu/scale chéo, Huyền đứng giữa, khung cửa chia, không dàn hàng | 2048×1152 | `bce9650d379f` |

- Caveat giữ nguyên: Kim vét xám / Tân vét trắng theo brief hiện hành, khóa cũ Kim trắng/Tân đen chưa chốt; Tân có thể còn hơi bảnh ở cận — để QA độc lập chấm, section gen không kết luận.
- Việc tiếp: QA độc lập (`image-qa`, session riêng) chấm 10 take trên DEF-1..DEF-8 + BP-05/Anti-Stage; Major còn lại thì regen tiếp Intent-Lock, Minor giữ theo quy tắc owner.

## Independent QA 2026-12-29 (section tách gen, skill image_qa)
Toàn SC10: PASS 27 Minor 34 Major 10. Regen 10 Major, QA lại độc lập: PASS 7 Minor 3 Major 0. KF03a cũ PASS trong log cùng-session là sai; lỗi ghế/gió/vô-lăng đã sửa v3 Minor.

## Nghệ thuật + lớp chiều sâu 2026-12-29 (owner: KF03h-v2 thiếu nghệ thuật; hỏi 4 lớp/neo mặt phẳng)
Định nghĩa rule: không có '4 lớp hình ảnh' — rule 12 có 3 lớp thông tin (sự kiện/subtext/điện ảnh) + FG/MG/BG occlusion + 7 trụ BP-05; '4 lớp' là âm thanh.
KF03h: v3 thơ/negative space mạnh nhưng QA độc lập Major drift (mất WS/địa lý giường, sáng đảo phía Kim, chăn chưa ngang vai). Gen v4 Intent-Lock: FG màn/MG giường chéo nệm trống/BG tường-chớp, sáng lạnh qua mặt Huyền. QA độc lập Minor ACCEPT_MINOR.
Rà lớp master/đại diện SC10 (13): Đủ 10 Minor 2 (KF03a-v3, KF08a thiếu negative space) Major 1 (KF09a-v2 lineup). SC11 (10): Đủ 8 Minor 2 Major 0. SC12 (11): Đủ 8 Minor 3 Major 0. Không bệnh mặt phẳng hệ thống; cảnh báo FG-trái lặp ~10/13 SC10.
KF09a gen v3 REGEN_PACKET 3 độ sâu/kích cỡ khác nhau. QA độc lập Minor ACCEPT_MINOR. Take 06 gán KF03h-v4, KF09a-v3. Chưa commit/push.
