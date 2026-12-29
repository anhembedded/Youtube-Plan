# IMAGE QA LOG — SC-11 Picnic đồi cỏ và chiếc xe bên cánh đồng (2026-12-29)

**Verdict: APPROVE BATCH chờ owner duyệt** — 139 nhịp: 84 gen (10 MASTER_KF 2048×1152 + 34 NEW_IMG + 40 EDIT_FROM_KF 1920×1080), 36 VIDKIT_REFRAME + 19 HOLD không gen. QA soi contact sheet toàn bộ 84 + full-size master/macro; cùng session gen nên độc lập giảm, owner là chốt cuối.

**Outfit lock:** Huyền áo dài lụa xanh ngọc ôm eo + quần trắng, tóc đen dài uốn sóng, son đỏ (phai một nửa/tóc rối nhẹ từ KF09a), giày cao gót; mặt ref-08 tuổi 20–21, má/mày/mắt tự nhiên. Tân vét trắng, nhẫn kim cương tay trái, vệt son đỏ ve áo KF07a/KF06b_58_0 (mờ ở 08b_66_0). Bà Hội áo dài nâu + khăn choàng, ngủ gật/giữ cửa. Caveat: khóa vét hiện hành theo brief (Tân trắng) — khóa cũ trong chat chưa chốt, không tự đổi. Kim không xuất hiện trực diện SC-11 (chỉ cổng nhà/bàn tiệc vắng).

**Major đã gen lại v2 (7, ghi đè cùng tên take):** KF01b_5_1 ngoài xe→trong xe quay kính; KF02d_17_0 ngồi→đứng; KF03c_24_0 toàn thân→macro ngón tay chạm; KF03c_34_0 thiếu Tân→hai bóng hôn xa; KF04b_49_0 trống người→xe trước cổng+bà Hội/Huyền; KF06b_62_0 dáng tựa xe lạ→bước lên xe phố đêm; KF08b_73_1 giống toa tàu→kính xe hơi nước. Fix Check + Intent Regression: đạt, không trôi outfit/eyeline/withhold.

**Counts sau v2:** PASS 74 / Minor 10 (giữ, owner quyết) / Major 0 / Critical 0.

| Take | Mode | Verdict | Ghi chú |
|---|---|---|---|
| `SC11-KF01a.png` | MASTER_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF01b_1_1.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF01b_2_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF01b_2_1.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF01b_3_0.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF01b_4_1.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF01b_5_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF01b_5_1.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi (v2) |
| `SC11-KF01b_6_0.png` | NEW_IMG | Minor | DEF-7 vai bà Hội FG chiếm khung, vẫn đọc được chiều sâu |
| `SC11-KF01b_7_1.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF02a.png` | MASTER_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF02c_9_0.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF02c_9_1.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF02c_10_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF02c_11_1.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF02c_12_0.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF02c_13_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF02c_13_2.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF02c_13_3.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF02d_14_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF02d_15_0.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF02d_17_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi (v2) |
| `SC11-KF02d_18_0.png` | NEW_IMG | Minor | DEF-7 chưa thấp sát chân như brief, ý đứng yên vẫn rõ |
| `SC11-KF02d_20_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF03c_21_1.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF03a.png` | MASTER_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF03c_23_1.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF03c_24_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi (v2) |
| `SC11-KF03c_25_1.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF03c_26_0.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF03c_28_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF03c_30_0.png` | NEW_IMG | Minor | DEF-7 hai người ngồi đá khi cười khẽ, không phá intent |
| `SC11-KF03c_31_1.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF03c_32_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF03c_33_1.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF03c_34_0.png` | NEW_IMG | Minor | DEF-7 bóng hôn rất xa/nhỏ (withhold đúng, v2) (v2) |
| `SC11-KF03c_35_1.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF03c_36_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF03c_37_1.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF03c_38_0.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF04a.png` | MASTER_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF04b_41_0.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF04b_42_1.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF04b_42_2.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF04b_43_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF04b_43_1.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF04b_44_0.png` | NEW_IMG | Minor | DEF-6 bà Hội không rõ ở hậu cảnh |
| `SC11-KF04b_46_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF04b_47_0.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF05a.png` | MASTER_KF | Minor | DEF-5 gương chiếu hậu hơi lớn, phản chiếu vẫn đúng hướng |
| `SC11-KF04b_49_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi (v2) |
| `SC11-KF04b_50_0.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF06a.png` | MASTER_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF06b_53_1.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF06b_53_2.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF06b_54_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF06b_54_1.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF07a.png` | MASTER_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF06b_57_1.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF06b_58_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF06b_58_1.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF06b_59_0.png` | NEW_IMG | Minor | DEF-6 kính hơi nước gần trừu tượng, đúng withhold |
| `SC11-KF06b_61_1.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF06b_62_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi (v2) |
| `SC11-KF06b_62_1.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF08b_63_1.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF08b_64_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF08b_65_1.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF08b_66_0.png` | NEW_IMG | Minor | DEF-6 vệt son ve áo mờ ở cỡ này (macro KF07a rõ) |
| `SC11-KF08b_67_1.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF08b_68_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF08b_69_1.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF08a.png` | MASTER_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF08b_71_1.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF08b_72_0.png` | EDIT_FROM_KF | Minor | DEF-2 bàn tiệc hơi sang hiện đại nhẹ |
| `SC11-KF08b_73_1.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi (v2) |
| `SC11-KF08b_74_0.png` | NEW_IMG | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF08b_75_1.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF08b_76_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF09a.png` | MASTER_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF09b_78_0.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF09b_80_1.png` | EDIT_FROM_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |
| `SC11-KF09b_81_0.png` | EDIT_FROM_KF | Minor | DEF-2 son phai một nửa chưa rõ ở cận mặt |
| `SC11-KF10a.png` | MASTER_KF | PASS | Đúng brief/outfit/anti-stage, tay/mặt ổn ở cỡ soi |

Không sửa 05/06, không commit/push. Internal QA PASS không phải owner approval.

## Regen Major 2026-12-29 — Intent-Lock (pending independent QA)

REGEN_PACKET fresh từ brief `subframes/SC10-12.md` + anchors (BP-06 style, ref-08 Huyền, `tan.png`, `ba-hoi-chaperone.png`, `huyen-outfits-missing.png` cho tay áo), **không đính ảnh lỗi** làm ref. Producer tự soi full-size/contact sheet để loại lỗi rõ (không tự chấm PASS — Constitution §1). Chưa commit/push.

| Frame | File v-next | KEEP (Intent-Lock) | CHANGE (Major fix) | Producer soi | Trạng thái |
|---|---|---|---|---|---|
| `SC11-KF01b_6_0` | `SC11-KF01b_6_0-v2.png` 1920×1080 | Im lặng hiểu ngầm trong xe, bà Hội ngủ FG, đường đèo nắng | **Lái trái**: Tân ghế trước-trái tay vô lăng bên trái, Huyền ghế trước-phải không vô lăng | Đúng seating map khi soi | Pending independent QA |
| `SC11-KF02d_20_0` | `SC11-KF02d_20_0-v2.png` 1920×1080 | Phiến đá lệch cao độ, Huyền cúi đầu, bóng Tân chạm gót, áo xanh ngọc/vét trắng | **Đầu Tân hiện rõ** trọn trong khung, có headroom | Đầu/mặt Tân rõ; hai người hơi xa (QA cân nhắc) | Pending independent QA |
| `SC11-KF03c_21_1` | `SC11-KF03c_21_1-v2.png` 1920×1080 | Hai tay cách một gang, không mặt, withhold | **Nhẫn kim cương ngón út tay trái** Tân (ngón nhỏ nhất ngoài cùng, xa ngón cái) | Zoom crop: nhẫn đúng ngón út | Pending independent QA |
| `SC11-KF03c_24_0` | `SC11-KF03c_24_0-v4.png` 1920×1080 | Macro đầu ngón tay chạm mu tay Huyền, không mặt | **Nhẫn ngón út tay trái**; ngón trỏ chạm trần không nhẫn | v3 nhẫn rơi ngón trỏ → bỏ, không dùng; v4 nhẫn ngón út | Pending independent QA |
| `SC11-KF03c_33_1` | `SC11-KF03c_33_1-v4.png` 1920×1080 | Huyền không tránh nữa, dừng trước nụ hôn, áo xanh ngọc/vét trắng, chiều vàng Tam Thanh | Withhold hôn đầu: wide distant, hai bóng nhỏ rim-lit trên phiến đá, đầu nghiêng về nhau **chưa chạm**, khe sáng rõ giữa hai mặt, không cận hôn | Soi full-size: đúng xa/bóng/khe sáng; v2 đứng thẳng cách nhau + v3 mũi gần chạm → bỏ, không dùng | Pending independent QA |
| `SC11-KF05a` | `SC11-KF05a-v3.png` 2048×1152 | Chạm mắt qua gương, bà Hội vô tư, chiều về Hà Nội, lái trái | **Vật lý gương**: gương chỉ phản chiếu mắt/mặt trên hai người, không phản chiếu đường phía trước | v2 thừa vô lăng tiền cảnh → bỏ, không dùng; v3 một vô lăng, gương đúng hướng | Pending independent QA |
| `SC11-KF08b_66_0` | `SC11-KF08b_66_0-v2.png` 1920×1080 | Đêm xe lạnh, vai Huyền mờ FG, vệt son ve áo, withhold T216 | **Tân profile lái, hai tay vô lăng, không stage/frontal** | Profile nhìn đường, tay trên vô lăng, vệt son rõ | Pending independent QA |

File trung gian lỗi giữ trên đĩa nhưng **không phải take**: `SC11-KF03c_24_0-v3.png`, `SC11-KF05a-v2.png`, `SC11-KF03c_33_1-v2.png`, `SC11-KF03c_33_1-v3.png`. Take gán trong `06_COMIC_PAGE_DIRECTION.md` §Take SC-11. Internal producer soi không phải independent QA PASS, không phải owner approval.

## Regen 3 Major sau independent QA 2026-12-29 (pending QA)

REGEN_PACKET fresh từ brief `subframes/SC10-12.md` + anchors (`tan.png`, `huyen-outfits-missing.png`, ref-08 Huyền identity-only cho KF33_1), **không đính ảnh lỗi** (v2/v4/v4) làm ref. Producer soi full-size + crop zoom KF21_1 để loại lỗi rõ, không tự chấm PASS. Chưa commit/push, chưa owner duyệt.

| Frame | File v-next | KEEP (Intent-Lock) | CHANGE (Major fix) | Producer soi | Trạng thái |
|---|---|---|---|---|---|
| `SC11-KF03c_21_1` | `SC11-KF03c_21_1-v3.png` 1920×1080 | Hai tay buông cách một gang, không mặt, áo xanh ngọc/vét trắng, phiến đá, nắng chiều | Nhẫn kim cương **ngón út tay TRÁI** Tân: ngón cái phía trong hướng về tay Huyền, nhẫn ở ngón nhỏ nhất ngoài cùng đối diện ngón cái | Crop zoom: đếm ngón cái→trỏ→giữa→áp út→út, nhẫn đúng ngón út ngoài cùng | Pending independent QA |
| `SC11-KF03c_24_0` | `SC11-KF03c_24_0-v5.png` 1920×1080 | Macro chạm tay đầu tiên, không mặt, cỏ/phiến đá Tam Thanh, nắng ấm | Chỉ **đầu ngón trỏ** Tân chạm khẽ mu bàn tay Huyền, các ngón còn lại co/lift xa, không cả bàn tay phủ/nắm/đè | Soi full-size: một điểm chạm đầu ngón, lòng bàn tay Tân cách rõ tay Huyền | Pending independent QA |
| `SC11-KF03c_33_1` | `SC11-KF03c_33_1-v5.png` 1920×1080 | Withhold hôn đầu wide xa, áo xanh ngọc/vét trắng, chiều vàng Tam Thanh, dừng trước nụ hôn | Thân/đầu hai người **nghiêng hẳn về nhau**, khe hẹp giữa hai mặt, không đứng thẳng cách nhau | Soi full-size: hai bóng nhỏ nghiêng vào nhau, khe sáng hẹp, môi chưa chạm | Pending independent QA |

Take gán trong `06_COMIC_PAGE_DIRECTION.md` §Take SC-11 (dòng 26/28/35 trỏ v3/v5/v5). Bản cũ v2/v4/v4 giữ trên đĩa, ngoài timeline.

## Regen SC11-KF03c_24_0 v6 — 2026-12-29 (pending QA)

REGEN_PACKET fresh từ brief `subframes/SC10-12.md` + BP-06 style ref (golden daylight) + `tan.png` (tay áo vét trắng/nhẫn) + `huyen-outfits-missing.png` (tay áo xanh ngọc), **không đính ảnh lỗi v5** làm ref. Producer soi full-size để loại lỗi rõ, không tự chấm PASS (Constitution §1). Chưa commit/push, chưa owner duyệt.

| Frame | File v-next | KEEP (Intent-Lock) | CHANGE (fix) | Producer soi | Trạng thái |
|---|---|---|---|---|---|
| `SC11-KF03c_24_0` | `SC11-KF03c_24_0-v6.png` 1920×1080 | Macro chạm tay đầu tiên, không mặt, tay áo vét trắng/xanh ngọc, phiến đá/cỏ Tam Thanh, nắng ấm | Chỉ **đầu ngón trỏ** Tân chạm một điểm trên mu bàn tay Huyền; nhẫn kim cương **rõ** trên **ngón út tay trái** (ngón nhỏ nhất, co lại, ngoài cùng phía trên); **ngón cái tường minh** ở phía dưới đối diện, tách khỏi bốn ngón, không nhẫn; các ngón còn lại co/lift, không phủ/nắm/đè | Soi full-size: đếm đủ 5 ngón tay trái Tân (cái dưới → trỏ chạm → giữa/áp út co → út ngoài cùng đeo nhẫn kim cương sáng rõ), một điểm chạm đầu ngón, lòng bàn tay cách rõ tay Huyền | Pending independent QA |

Take gán trong `06_COMIC_PAGE_DIRECTION.md` §Take SC-11 dòng 28 trỏ v6. Bản cũ v5 giữ trên đĩa, ngoài timeline.

## Independent QA 2026-12-29 (section tách gen, skill image_qa)
Toàn SC11: PASS 27 Minor 50 Major 7. Regen, QA lại còn 3 Major, regen tiếp; KF03c_24_0-v6 QA PASS, KF03c_21_1-v3 Minor, KF03c_33_1-v5 Minor. Major còn 0.

## Independent QA tactile mới — 2026-12-29 (section tách producer, chờ owner duyệt)

> Soi full-size 1920×1080 từng khung + crop phóng tay/mặt đếm ngón, đối chiếu brief `subframes/SC10-12.md`. Không gen/sửa/commit. Internal QA không phải owner duyệt.

| Frame | QA | Nhận xét / DEF | Fix route |
|---|---|---|---|
| `SC11-KF04b_42_3.png` | **Major** | DEF-3: crop tay chỉ đếm được **4 đầu ngón (ngón cái + 3 ngón dài)** — một ngón dài mất/gộp vào ngón kề, không có đầu ngón út tách rõ; tay macro focal + quiet-hold nên lộ. Còn lại đúng brief: tay áo lụa xanh ngọc chạm hờ đá xám rêu, cỏ FG mờ, nắng chiều tím-vàng, bóng Tân mờ rìa phải, 0 mặt/0 ôm hôn. | `REGEN_PACKET` fresh (không đính ảnh lỗi): giữ packet đá/cỏ/áo xanh ngọc, tay đủ **5 ngón tách tự nhiên** (4 dài + cái) |
| `SC11-KF06b_56_0.png` | Minor | DEF-7/6 Minor: mặt da nâu đọc hơi như mặt bàn, khoang xe/đèn xanh chỉ gợi qua vệt xanh mờ BG, chưa rõ tay nắm/ghế xe. Tay đủ 5 ngón (út mảnh nhưng có đầu ngón tách), da matte, tay áo xanh ngọc, withhold trọn, 0 gợi dục/chữ. | `ACCEPT_MINOR` |
| `SC11-KF06b_56_1.png` | Minor | DEF-6/7 Minor: kính hậu chưa đọc rõ là mặt kính (gioăng cong trái/dưới hơi trừu tượng), cây gạo/trăng sau sương nét hơn mức nhòe brief; giọt ngưng tụ + vệt trượt đúng focal, 0 người, 0 hạt mưa procedural, 0 chữ/biển số. | `ACCEPT_MINOR` |
| `SC11-KF06b_57_0.png` | Minor | DEF-8/4 Minor: da mặt hơi bóng ẩm dưới ánh xanh, bokeh vàng ngoài kính phải nổi hơn "kính mờ xanh đen" brief. Mặt 3/4 mi khép hờ, son đỏ sẫm, cổ áo dài xanh ngọc kín, vai FG tối che nửa khung, withhold đạt, tuổi ~20–21. | `ACCEPT_MINOR` |

**Verdict tactile SC11: PASS 0 / Minor 3 / Major 1 / Critical 0 — REVISE 1 FRAME (`KF04b_42_3`, chặn timeline tới khi gen lại + QA hồi quy).**

## QA hồi quy v2 — KF04b_42_3-v2 (2026-12-29, độc lập, chờ owner duyệt)

> Soi full-size `SC11-KF04b_42_3-v2.png` (1920×1080) + crop phóng tay đếm ngón, đối chiếu brief `subframes/SC10-12.md` §`SC11-KF04b_42_3` và lỗi Major DEF-3 của bản gốc ở trên. Không gen, không sửa `06_COMIC_PAGE_DIRECTION.md`, không commit. Internal QA không phải owner duyệt.

| Take | QA | Fix Check | Director-Intent Regression Check | Fix route |
|---|---|---|---|---|
| `SC11-KF04b_42_3-v2.png` | **Minor** | **Đạt:** crop tay đếm đủ **5 ngón tách rõ tự nhiên** — ngón cái (móng rõ, phía dưới) + 4 ngón dài xếp chéo (trỏ/giữa/áp út có đầu ngón + móng riêng, út ngắn nhất ở sau cùng có đầu ngón tách khỏi áp út), không ngón mất/gộp như bản gốc; khớp/đốt/móng sạch tự nhiên không sơn, da matte mịn, chịu được quiet-hold 1.03. | **Giữ ý đồ:** tay áo/nếp lụa **xanh ngọc** chạm mặt đá xám phủ rêu khô trên đồi cỏ, cỏ khô FG mờ rìa khung, nắng chiều muộn ấm lướt mu bàn tay đối bóng lạnh xanh tím thung lũng, bóng Tân mờ lệch xa rìa phải trong sương tím nhạt, 0 lộ mặt/0 ôm hôn trực diện/0 chữ/0 hạt mưa — đúng nhịp mở lòng im lặng trước tiếng ho bà Hội. **Minor DEF-7 giữ:** bàn tay đặt phẳng cả bàn lên đá hơn là "chạm hờ đầu ngón tay/run nhẹ do dự" của brief, và tà vải xanh trái khung hơi trong như voan; không phá subtext/eye-path (đầu ngón → nếp lụa → bóng Tân), không chặn timeline. | `ACCEPT_MINOR` — đủ điều kiện trình owner duyệt, không gen lại vì lỗi này |

**Verdict hồi quy: KF04b_42_3-v2 Minor giữ, hết Major chặn timeline của khung này.** Lô tactile SC11 nếu thay take bằng v2: **PASS 0 / Minor 4 / Major 0 / Critical 0** — trình owner duyệt; owner là mắt cuối, internal QA không phải owner duyệt.
