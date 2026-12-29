# IMAGE_QA_LOG — SC-12 Người chồng đã biết (2026-12-29, chờ owner duyệt)

> QA nội bộ cùng agent gen (reduced independence theo skill image_qa — owner là mắt cuối). Soi contact sheet toàn bộ 49 + full-size/crop các khung macro tay, đồng hồ, giấy, 2 khung v2. Minor giữ, Major gen lại.

## Tổng hợp

- Nhịp: **87** (442.09s) = **49 gen** (8 MASTER_KF 2048×1152 + 18 NEW_IMG + 23 EDIT_FROM_KF, phụ 1920×1080) + **38 nhịp 0-gen** (24 VIDKIT_REFRAME + 14 HOLD, không gen).
- Kết quả QA: **PASS 39 / Minor 10 / Major 0 / Critical 0** sau gen lại 2 Major (xem dưới). Internal QA không phải owner duyệt.
- Master trước, subframe refer master tương ứng + anchor (Huyền `ref-08` 20–21 identity-only, Kim `kim.png`); không copy bố cục/pose anchor, áo trắng ref-08 không lọt vào cảnh.
- Withhold cảnh đánh: KF03d tường trống 0 người/0 bạo lực; KF03e/KF04a chỉ hậu quả nằm giường, 0 vết thương/máu/bầm đặc tả. `[NO-HUMOR ZONE]` toàn cảnh.
- Má/mày/mắt: tự nhiên, không má hồng/mắt đỏ sưng; tay macro (KF07a, KF06b_25_1, KF06b_34_0) đúng 5 ngón, giấy chỉ nét chì mờ không đọc được.

## Outfit theo bối cảnh

| Bối cảnh | Huyền | Kim |
|---|---|---|
| Phòng khách đối chất (KF01–KF03d) | Áo dài lụa **xanh đen đậm** đứng đắn, quần sẫm, tóc đen dài uốn sóng gọn, son phai nhạt, hoa tai nụ nhỏ | **Vét xám** 3 mảnh, sơ mi trắng, cà vạt sẫm, không ria/không kính/không mũ trong nhà |
| Phòng ngủ sau ngất → quỳ xin (KF03e–KF05b) | **Cùng áo dài xanh đen đậm nhàu**, tóc rối nhẹ, mặt tái (chưa kịp thay đồ) | Vét xám như trên |
| Bàn giấy thú tội (KF06–KF07b) | Áo dài xanh đen đậm nhàu, tóc rối nhẹ | Vét xám; giấy gấp cất túi ngực (KF07b) |
| Cửa khép/10 ngày (KF08) | Trùm chăn góc giường (áo nhàu cũ bên dưới) | Vét xám, nhặt mũ phớt khi ra cửa (KF08b_39_1) |

> **Caveat khóa cũ:** Kim gen theo brief/subframes hiện hành = **vét xám** (khớp `kim.png`). Khóa cũ trong chat từng là Kim vét trắng / Tân đen / Quý trắng — xung đột chưa được owner chốt; cảnh này không tự đổi sang khóa cũ.

## Major đã gen lại (Intent-Lock Diff)

- `SC12-KF05b_15_0` v1 DEF-7 Major: gần trùng bố cục master KF04a, Huyền vẫn nằm phẳng. KEEP ý đồ Kim cầm giấy giảng/Huyền yếu nghe; CHANGE góc từ cuối giường, Huyền gượng ngồi tựa gối, Kim nghiêng đọc giấy. → **v2 PASS** (fix đạt, không lệch ý đồ). v1 giữ trên đĩa, không vào timeline.
- `SC12-KF05b_19_0` v1 DEF-7 Major: gần trùng góc cao rộng KF05a. KEEP Huyền quỳ nhỏ/Kim xa; CHANGE góc ngang bàn viết phía đối diện, mặt bàn+bút chì FG, trần đè thấp. → **v2 Minor** (dầm tối nặng). v1 giữ trên đĩa, không vào timeline.

## Bảng take

| Nhịp | Mode | Take | QA | Ghi chú |
|---|---|---|---|---|
| `SC12-KF01a` | MASTER_KF | `SC12-KF01a.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF01b_2_0` | NEW_IMG | `SC12-KF01b_2_0.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF01b_2_1` | EDIT_FROM_KF | `SC12-KF01b_2_1.png` | Minor | DEF-7 Minor: Kim ngồi khoanh tay thay vì đứng; ánh mắt nhìn lâu + vai Huyền FG đúng |
| `SC12-KF01b_2_3` | NEW_IMG | `SC12-KF01b_2_3.png` | Minor | DEF-8 Minor: môi/má hơi hồng hơn khóa son phai, vẫn tự nhiên, không má hồng búp bê |
| `SC12-KF01b_3_0` | EDIT_FROM_KF | `SC12-KF01b_3_0.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF01b_4_1` | NEW_IMG | `SC12-KF01b_4_1.png` | Minor | DEF-7 Minor: cười nhạt hơi hiền, chưa đủ cay; ánh mắt lạnh giữ được |
| `SC12-KF01b_5_0` | NEW_IMG | `SC12-KF01b_5_0.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF01b_5_1` | EDIT_FROM_KF | `SC12-KF01b_5_1.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF01b_6_0` | EDIT_FROM_KF | `SC12-KF01b_6_0.png` | Minor | DEF-7 Minor: Huyền ngồi nhìn lên thay vì khuất sau bàn; Kim chống tay kết tội đúng |
| `SC12-KF01b_7_1` | NEW_IMG | `SC12-KF01b_7_1.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF01b_8_0` | NEW_IMG | `SC12-KF01b_8_0.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF02a` | MASTER_KF | `SC12-KF02a.png` | Minor | DEF-7 Minor: Huyền ngồi bên ghế thay vì đứng nhỏ lại; OTS vai Kim + bóng đổ đúng |
| `SC12-KF02c` | EDIT_FROM_KF | `SC12-KF02c.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF02d_10_1` | EDIT_FROM_KF | `SC12-KF02d_10_1.png` | Minor | DEF-6 Minor: mặt đồng hồ có vạch số mờ, không đọc được số cụ thể ở full-size |
| `SC12-KF02d_10_2` | NEW_IMG | `SC12-KF02d_10_2.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF02d_11_0` | EDIT_FROM_KF | `SC12-KF02d_11_0.png` | Minor | DEF-6 Minor: tờ giấy trên bàn xuất hiện sớm hơn mạch giấy thú tội; tay chỉ bàn đúng |
| `SC12-KF02d_11_1` | NEW_IMG | `SC12-KF02d_11_1.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF03a` | MASTER_KF | `SC12-KF03a.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF03d` | NEW_IMG | `SC12-KF03d.png` | Minor | DEF-4 Minor: vệt sáng chéo trên tường hơi nhân tạo; withhold tuyệt đối đạt (0 người/0 bạo lực) |
| `SC12-KF03e` | EDIT_FROM_KF | `SC12-KF03e.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF04a` | MASTER_KF | `SC12-KF04a.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF05b_15_0` | NEW_IMG | `SC12-KF05b_15_0-v2.png` | PASS | v2 sau Major trùng master; góc cuối giường, Huyền gượng ngồi |
| `SC12-KF05b_15_1` | EDIT_FROM_KF | `SC12-KF05b_15_1.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF05b_16_0` | EDIT_FROM_KF | `SC12-KF05b_16_0.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF05a` | MASTER_KF | `SC12-KF05a.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF05b_18_1` | NEW_IMG | `SC12-KF05b_18_1.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF05b_18_2` | EDIT_FROM_KF | `SC12-KF05b_18_2.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF05b_19_0` | NEW_IMG | `SC12-KF05b_19_0-v2.png` | Minor | DEF-7 Minor (v2): dầm/trần tối trên khung hơi nặng; góc mới khác hẳn master, ý đồ giữ |
| `SC12-KF05b_20_0` | EDIT_FROM_KF | `SC12-KF05b_20_0.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF06a` | MASTER_KF | `SC12-KF06a.png` | Minor | DEF-3/7 Minor: tay Kim cử chỉ hơi lửng, mặt hơi cười; giấy đẩy qua bàn + Huyền khép nép đúng |
| `SC12-KF06b_24_0` | EDIT_FROM_KF | `SC12-KF06b_24_0.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF06b_25_1` | NEW_IMG | `SC12-KF06b_25_1.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF06b_26_0` | NEW_IMG | `SC12-KF06b_26_0.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF06b_27_1` | EDIT_FROM_KF | `SC12-KF06b_27_1.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF06b_28_0` | EDIT_FROM_KF | `SC12-KF06b_28_0.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF06b_29_1` | NEW_IMG | `SC12-KF06b_29_1.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF06b_30_0` | NEW_IMG | `SC12-KF06b_30_0.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF06b_32_0` | EDIT_FROM_KF | `SC12-KF06b_32_0.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF06b_34_0` | NEW_IMG | `SC12-KF06b_34_0.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF06b_36_0` | EDIT_FROM_KF | `SC12-KF06b_36_0.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF06b_37_1` | NEW_IMG | `SC12-KF06b_37_1.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF07a` | MASTER_KF | `SC12-KF07a.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF07b` | EDIT_FROM_KF | `SC12-KF07b.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF08b_39_1` | EDIT_FROM_KF | `SC12-KF08b_39_1.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF08b_40_0` | EDIT_FROM_KF | `SC12-KF08b_40_0.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF08a` | MASTER_KF | `SC12-KF08a.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF08b_42_1` | EDIT_FROM_KF | `SC12-KF08b_42_1.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF08b_43_0` | EDIT_FROM_KF | `SC12-KF08b_43_0.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |
| `SC12-KF08b_45_1` | EDIT_FROM_KF | `SC12-KF08b_45_1.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage/withhold theo mục |

Không sửa `05_SCRIPT.md`/`06_COMIC_PAGE_DIRECTION.md`, không commit/push. Chờ owner duyệt toàn bộ 49 take.

## Regen Major v-next — PENDING independent QA (producer generation only)

> 9 frame gen lại tươi `REGEN_PACKET` từ anchor (`kim.png` / `ref-08` identity-only) + BP-06 style ref, **không đính ảnh lỗi** làm ref bố cục. Producer đã soi full-size từng file; ghi chú dưới là quan sát producer, **không phải PASS** — chờ `image-qa` độc lập chấm DEF-1..DEF-8, rồi owner duyệt. Bản cũ giữ trên đĩa, ngoài timeline. Không commit/push.

| Frame | Take v-next | Intent-Lock Diff (KEEP → CHANGE) | Producer soi full-size |
|---|---|---|---|
| `SC12-KF01b_4_1` | `SC12-KF01b_4_1-v2.png` (1920×1080) | KEEP cười nhạt lạnh/Kim vét xám/chiều xám → CHANGE biểu cảm cay độc rõ + tương tác OTS Huyền FG | Nhếch mép khinh, mày hạ, mắt khóa Huyền sau vai; tương tác 2 người rõ |
| `SC12-KF03d` | `SC12-KF03d-v2.png` (1920×1080) | KEEP withhold tuyệt đối 0 người/tường trống/tách trà nguội → CHANGE nguồn sáng vật lý rõ | Ánh sáng chỉ từ khe chớp cửa sổ phải, vệt song song nhất quán tường+sàn |
| `SC12-KF05b_16_0` | `SC12-KF05b_16_0-v2.png` (1920×1080) | KEEP Huyền trượt sàn gạch/Kim đứng không đỡ → CHANGE đúng 1 giường | 1 giường/1 đầu giường trái; Huyền áo dài xanh đen nhàu trên gạch, Kim xa phải |
| `SC12-KF05b_18_2` | `SC12-KF05b_18_2-v2.png` (1920×1080) | KEEP tay chắp van xin/gấu quần Kim → CHANGE macro tay, 0 mặt | Macro tay chắp đầy khung, 0 mặt/tóc; giày+gấu quần xám BG mờ |
| `SC12-KF05b_19_0` | `SC12-KF05b_19_0-v3.png` (1920×1080) | KEEP Huyền quỳ nhỏ/trần đè/bàn FG → CHANGE đầu Kim nguyên vẹn trong khung + 0 giấy sớm | Đầu Kim trọn + headroom; mặt bàn FG trống, 0 giấy/bút |
| `SC12-KF06b_29_1` | `SC12-KF06b_29_1-v2.png` (1920×1080) | KEEP mắt khựng vu oan/giấy 0 chữ đọc được → CHANGE giấy cầm 2 tay + mặt tái rõ | Giấy cầm 2 tay mép dưới, mặt tái trên mép giấy, nét mờ không đọc được |
| `SC12-KF06b_34_0` | `SC12-KF06b_34_0-v2.png` (1920×1080) | KEEP cầm bút run/giấy trắng kê bìa sách/0 mặt → CHANGE macro grip bút chì đúng | Tripod grip rõ (cái–trỏ–giữa), ngòi chạm giấy trắng; lọ mực mép trái là prop phụ |
| `SC12-KF07a` | `SC12-KF07a-v2.png` (2048×1152) | KEEP macro ký/0 mặt/0 chữ đọc được → CHANGE đang ký, chưa điểm chỉ + grip đúng | Tripod grip, vệt chì nguệch không đọc được, 0 dấu điểm chỉ/mực trên giấy |
| `SC12-KF08b_39_1` | `SC12-KF08b_39_1-v2.png` (1920×1080) | KEEP Kim nhặt mũ phớt/bút chì trơ/cửa mở → CHANGE 0 giấy trên bàn + chăn tách riêng | Bàn chỉ 1 bút chì; Huyền dưới chăn trên giường trái tách hẳn Kim phải |

## Independent QA 2026-12-29 (section tách gen, skill image_qa)
Toàn SC12: PASS 16 Minor 24 Major 9. Regen 9, QA lại: PASS 1 Minor 8 Major 0. KF07a bỏ điểm chỉ chờ owner chốt brief.

## Anti-stage re-audit + regen 2026-12-29 (owner chê KF05b_19_0-v3 kịch)
Section image-qa độc lập rà DEF-7 frame nhiều người SC12 (49 take): PASS 20 Minor 6 Major 2 Critical 0 N/A 21. Major: KF05b_16_0-v2 dollhouse/Kim catalog, KF05b_19_0-v3 kịch (bàn FG băng ngang sân khấu, Huyền+Kim dàn trục X, thêm Kim trái brief 1 người). Minor giữ: KF01b_2_1, KF01b_3_0, KF04a, KF05b_18_1, KF06b_36_0, KF08b_39_1-v2.
Intent-Lock KF05b_19_0: KEEP Huyền quỳ một mình áo dài xanh đen nhàu/chắp tay/cửa đóng/FG bàn/NO-HUMOR → CHANGE bỏ Kim, POV chéo occlusion bàn+màn, Huyền lệch trục cúi đầu, light split. Gen v4 REGEN_PACKET không đính ảnh lỗi. QA độc lập: Minor ACCEPT_MINOR (hết kịch; mood sụp cam chịu hơn kêu van, tóc/vải hơi ướt, amber ấm).
KF05b_16_0: v3 QA Major (Kim mất đầu ngoài ngưỡng cửa) không vào timeline; v4 Kim trong phòng đủ đầu nhìn xuống. QA độc lập: Minor ACCEPT_MINOR (tối black-crush, Kim gầy hơn anchor, tóc hơi ướt).
Take 06 đã gán v4 cả hai. Chưa commit/push, chờ owner duyệt.

## Anti-stage cụm KF08 + regen 2026-12-29 (owner chê KF08b_39_1-v2 kịch)
QA độc lập DEF-7 cụm KF08 (6 frame): PASS 0 Minor 4 Major 2. Major: KF08b_39_1-v2 (dollhouse, Kim catalog nhìn camera, Huyền lộ mặt phá withhold), KF08b_45_1 (dollhouse copy bố cục KF08a/40_0, thiếu khung cửa FG). Minor giữ: KF08b_40_0, KF08a, KF08b_42_1, KF08b_43_0. Lỗi hệ thống: 40_0/KF08a/45_1 dùng chung vantage phòng ngủ.
Intent-Lock KF08b_39_1: KEEP Kim nhặt mũ phớt/bút chì trơ/cửa mở/NO-HUMOR → CHANGE POV chéo cạnh bàn, Kim 3/4 lưng bước ra không nhìn camera, giường khuất màn không lộ Huyền. Gen v3 REGEN_PACKET (kim.png + BP-06, không đính ảnh lỗi). QA độc lập: Minor ACCEPT_MINOR (hết kịch; mỉa mai chưa sắc, full-body thay MS, mặt trẻ/gầy hơn anchor).
Intent-Lock KF08b_45_1: KEEP kết lạnh/bóng nhỏ trùm chăn/tường xám trống → CHANGE FG khung cửa hai mép, giường chéo, bỏ catalog đồ đạc/tranh/cửa sổ. Gen v2. QA độc lập: Minor ACCEPT_MINOR (bóng người hơi khó đọc, nệm sáng hút mắt trước).
Take 06 gán v3/v2. Chưa commit/push, chờ owner duyệt.
