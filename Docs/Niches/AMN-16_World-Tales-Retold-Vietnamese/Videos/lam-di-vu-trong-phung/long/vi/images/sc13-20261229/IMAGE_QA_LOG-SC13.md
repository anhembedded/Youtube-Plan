# IMAGE_QA_LOG — SC-13 Người tình không muốn cưới (2026-12-29, chờ owner duyệt)

> QA nội bộ cùng agent gen (reduced independence — owner là mắt cuối, cần image-qa độc lập). Soi contact sheet 77 take timeline + crop KF07c + sheet v2. Minor giữ, Major gen lại v2.

## Tổng hợp

- Nhịp: **144** (746.05s) = **77 gen** (12 MASTER_KF 2048×1152 + 42 NEW_IMG + 23 EDIT_FROM_KF, phụ 1920×1080) + **67 nhịp 0-gen** (54 VIDKIT_REFRAME + 13 HOLD, không gen).
- Master gen trước riêng từng khung; subframe grid 2×2 refer master tương ứng + ref-08 (+ anchor nam khi có mặt), slice trim seam, upscale 1920×1080. KF12e gen riêng 1920. 4 v2 gen riêng 1920.
- Kết quả QA nội bộ: **PASS 67 / Minor 10 / Major 0 / Critical 0** sau gen lại 4 Major. Internal QA không phải owner duyệt.
- Mặt Huyền ref-08 20–22 oval thách thức, má/mày/mắt tự nhiên không má hồng/mắt đỏ (KF02e 1 giọt lệ đúng script; KF06j ửng xấu hổ rất nhẹ). Tay macro KF06a/h, KF08b, KF09i đúng ngón. Anti-stage, FG/MG/BG đủ; không copy bố cục anchor.

## Lệch đối chiếu trước gen (báo coordinator)

- **Tuổi Huyền:** subframes ghi ~24–26t (61 lượt), 06 master ghi ~21t, task chốt ref-08 **20–22** → gen theo task.
- **Outfit:** subframes cụ thể hơn 06 §1b (06: áo dài sẫm cũ/măng tô tối; subframes: áo dài lụa **nâu sẫm** cũ / măng tô dạ **than** + áo dài xám sờn) → gen theo subframes, không mơ hồ A/B. Xó bếp áo cánh nâu+quần đen búi thấp; biệt thự/nhà cha/phố sáng áo dài nâu sẫm tóc dài; tàu/Sài Gòn măng tô than. Tân vét trắng nhẫn ngón út trái, sau KF06d tháo nhẫn (KF06f/i, KF08 trống nhẫn); Kim vét xám (khóa cũ chat Kim trắng/Tân đen chưa chốt — không tự đổi).
- **KF10a:** subframes 4 vật (áo trắng, giày mòn, khăn tay rỗng, nhật ký) vs 06 khóa 3 vật (áo/giày/vở) → gen theo subframes 4 vật.
- **KF06j** brief má ửng vs khóa má tự nhiên → chỉ ửng rất nhẹ, không makeup.

## Major đã gen lại (Intent-Lock Diff)

- `KF02i` v1 DEF-6 Major: cầm giấy đọc sớm sai continuity (trước cảnh báo). KEEP cao góc bếp nhỏ/Huyền bé; CHANGE tay trống ôm gối, bỏ giấy. → **v2 PASS**.
- `KF05c` v1 DEF-7 Major: mặt Tân bị cắt cụt trên khung. KEEP thoái thác cạnh bàn đá; CHANGE medium đủ đầu/mặt, nhẫn trên bàn. → **v2 Minor** (sổ mờ).
- `KF05j` v1 DEF-7 Major: trùng bố cục master KF05a (cột giữa/Tân ngả ghế/Huyền cửa xa). KEEP tương phản sáng ấm–lạnh; CHANGE reverse OTS vai Tân, Huyền bên cửa sổ lạnh, sàn trống giữa. → **v2 PASS**.
- `KF05s` v1 DEF-7 Major: trùng master KF05a. KEEP nhún vai thừa nhận nhẹ; CHANGE two-shot gần qua lưng ghế, Huyền rìa phải gần hơn. → **v2 PASS**.
- v1 của 4 khung trên giữ trên đĩa, không vào timeline.

## Bảng take (timeline)

| # | Nhịp | Mode | Take | QA | Ghi chú |
|---|---|---|---|---|---|
| 1 | `SC13-KF01a` | MASTER_KF | `SC13-KF01a.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 2 | `SC13-KF04a` | MASTER_KF | `SC13-KF04a.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 3 | `SC13-KF04b` | NEW_IMG | `SC13-KF04b.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 4 | `SC13-KF04c` | EDIT_FROM_KF | `SC13-KF04c.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 5 | `SC13-KF02b` | NEW_IMG | `SC13-KF02b.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 6 | `SC13-KF02d` | NEW_IMG | `SC13-KF02d.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 7 | `SC13-KF02e` | EDIT_FROM_KF | `SC13-KF02e.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 8 | `SC13-KF02a` | MASTER_KF | `SC13-KF02a.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 9 | `SC13-KF02f` | NEW_IMG | `SC13-KF02f.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 10 | `SC13-KF02g` | EDIT_FROM_KF | `SC13-KF02g.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 11 | `SC13-KF02i` | NEW_IMG | `SC13-KF02i-v2.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 12 | `SC13-KF03b` | NEW_IMG | `SC13-KF03b.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 13 | `SC13-KF03a` | MASTER_KF | `SC13-KF03a.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 14 | `SC13-KF03c` | NEW_IMG | `SC13-KF03c.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 15 | `SC13-KF03d` | NEW_IMG | `SC13-KF03d.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 16 | `SC13-KF03f` | NEW_IMG | `SC13-KF03f.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 17 | `SC13-KF03g` | EDIT_FROM_KF | `SC13-KF03g.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 18 | `SC13-KF05b` | NEW_IMG | `SC13-KF05b.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 19 | `SC13-KF05c` | EDIT_FROM_KF | `SC13-KF05c-v2.png` | Minor | v2: sổ mở trên bàn nét mờ không đọc được |
| 20 | `SC13-KF05e` | NEW_IMG | `SC13-KF05e.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 21 | `SC13-KF05f` | EDIT_FROM_KF | `SC13-KF05f.png` | Minor | DEF-6 Minor: nhẫn ngón út không rõ trong cử chỉ tay |
| 22 | `SC13-KF05a` | MASTER_KF | `SC13-KF05a.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 23 | `SC13-KF05h` | NEW_IMG | `SC13-KF05h.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 24 | `SC13-KF05j` | EDIT_FROM_KF | `SC13-KF05j-v2.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 25 | `SC13-KF05l` | NEW_IMG | `SC13-KF05l.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 26 | `SC13-KF05m` | NEW_IMG | `SC13-KF05m.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 27 | `SC13-KF05o` | EDIT_FROM_KF | `SC13-KF05o.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 28 | `SC13-KF05q` | NEW_IMG | `SC13-KF05q.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 29 | `SC13-KF05s` | EDIT_FROM_KF | `SC13-KF05s-v2.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 30 | `SC13-KF05t` | NEW_IMG | `SC13-KF05t.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 31 | `SC13-KF05u` | NEW_IMG | `SC13-KF05u.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 32 | `SC13-KF06b` | NEW_IMG | `SC13-KF06b.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 33 | `SC13-KF06c` | NEW_IMG | `SC13-KF06c.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 34 | `SC13-KF06d` | EDIT_FROM_KF | `SC13-KF06d.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 35 | `SC13-KF06f` | NEW_IMG | `SC13-KF06f.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 36 | `SC13-KF06a` | MASTER_KF | `SC13-KF06a.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 37 | `SC13-KF06h` | EDIT_FROM_KF | `SC13-KF06h.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 38 | `SC13-KF06i` | NEW_IMG | `SC13-KF06i.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 39 | `SC13-KF06j` | EDIT_FROM_KF | `SC13-KF06j.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 40 | `SC13-KF06l` | NEW_IMG | `SC13-KF06l.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 41 | `SC13-KF08b` | NEW_IMG | `SC13-KF08b.png` | Minor | DEF-6 Minor: đọc như xé 1 tờ thành đôi thay vì 2 tờ nhận thực |
| 42 | `SC13-KF08a` | MASTER_KF | `SC13-KF08a.png` | Minor | DEF-6 Minor: 2 nhẫn tiền cảnh nhỏ, mảnh giấy rõ hơn nhẫn |
| 43 | `SC13-KF08d` | EDIT_FROM_KF | `SC13-KF08d.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 44 | `SC13-KF07a` | MASTER_KF | `SC13-KF07a.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 45 | `SC13-KF07c` | NEW_IMG | `SC13-KF07c.png` | Minor | DEF-6 Minor: cột báo là nét giả chữ không đọc được; ảnh vét trắng rõ dáng, mặt nhỏ |
| 46 | `SC13-KF07d` | EDIT_FROM_KF | `SC13-KF07d.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 47 | `SC13-KF07f` | NEW_IMG | `SC13-KF07f.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 48 | `SC13-KF07h` | EDIT_FROM_KF | `SC13-KF07h.png` | Minor | DEF-7 Minor: góc gần master KF07a (EDIT_FROM_KF), khác động tác xé dải |
| 49 | `SC13-KF07i` | NEW_IMG | `SC13-KF07i.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 50 | `SC13-KF09b` | NEW_IMG | `SC13-KF09b.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 51 | `SC13-KF09d` | EDIT_FROM_KF | `SC13-KF09d.png` | Minor | DEF-6 Minor: áp phích tường nền có nét giả chữ mờ không đọc được |
| 52 | `SC13-KF09e` | NEW_IMG | `SC13-KF09e.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 53 | `SC13-KF09h` | NEW_IMG | `SC13-KF09h.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 54 | `SC13-KF09i` | EDIT_FROM_KF | `SC13-KF09i.png` | Minor | DEF-6 Minor: thêm 1 tờ giấy mở cạnh tờ gấp (brief 1 tờ) |
| 55 | `SC13-KF09a` | MASTER_KF | `SC13-KF09a.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 56 | `SC13-KF09k` | NEW_IMG | `SC13-KF09k.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 57 | `SC13-KF10c` | NEW_IMG | `SC13-KF10c.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 58 | `SC13-KF10d` | NEW_IMG | `SC13-KF10d.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 59 | `SC13-KF10e` | EDIT_FROM_KF | `SC13-KF10e.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 60 | `SC13-KF10f` | NEW_IMG | `SC13-KF10f.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 61 | `SC13-KF10a` | MASTER_KF | `SC13-KF10a.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 62 | `SC13-KF10h` | NEW_IMG | `SC13-KF10h.png` | Minor | DEF-7 Minor: bố cục gần master KF11a (cùng ô cửa toa/crowd tiễn) |
| 63 | `SC13-KF10i` | EDIT_FROM_KF | `SC13-KF10i.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 64 | `SC13-KF11b` | NEW_IMG | `SC13-KF11b.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 65 | `SC13-KF11c` | NEW_IMG | `SC13-KF11c.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 66 | `SC13-KF11a` | MASTER_KF | `SC13-KF11a.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 67 | `SC13-KF11e` | EDIT_FROM_KF | `SC13-KF11e.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 68 | `SC13-KF11f` | NEW_IMG | `SC13-KF11f.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 69 | `SC13-KF11h` | NEW_IMG | `SC13-KF11h.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 70 | `SC13-KF11i` | EDIT_FROM_KF | `SC13-KF11i.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 71 | `SC13-KF11k` | NEW_IMG | `SC13-KF11k.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 72 | `SC13-KF11m` | EDIT_FROM_KF | `SC13-KF11m.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 73 | `SC13-KF11n` | NEW_IMG | `SC13-KF11n.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 74 | `SC13-KF12b` | NEW_IMG | `SC13-KF12b.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 75 | `SC13-KF12d` | EDIT_FROM_KF | `SC13-KF12d.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |
| 76 | `SC13-KF12e` | NEW_IMG | `SC13-KF12e.png` | Minor | DEF-7 Minor: Huyền rất nhỏ khó nhận diện giữa ngã tư (đúng ý chấm tối, va ly không rõ) |
| 77 | `SC13-KF12a` | MASTER_KF | `SC13-KF12a.png` | PASS | Đạt brief: outfit/mặt/tay/anti-stage theo mục |

---

## Review độc lập image-qa (2026-12-29, agent riêng không producer)

> Soi lạnh 77 take timeline theo thứ tự producer, đối chiếu `subframes/SC13-15.md` (phần SC-13) + khóa đã ghi ở đầu log (Huyền ref-08 20–22 thay brief 24–26; outfit theo subframes; Tân vét trắng nhẫn út trái, Kim vét xám). Phương pháp: contact sheet timeline 3×3 (720px/khung) + zoom crop riêng KF02g/KF02e/KF03g/KF06f/KF07c/KF10c. Chấm DEF-1..8. **Minor giữ, Major liệt kê — không tự gen, không sửa 06, không commit.** Internal QA không phải owner duyệt.

**Verdict: REVISE 2 FRAMES — PASS 50 / Minor 25 / Major 2 / Critical 0** (producer tự chấm PASS 67 / Minor 10 / Major 0; review độc lập hạ 17 khung).

### Major (chặn timeline tới khi gen lại — liệt kê, chưa gen)

| Take | DEF | Lỗi cụ thể | Fix route |
|---|---|---|---|
| `SC13-KF02g.png` | DEF-3/7 | Cánh tay + bàn tay tiền cảnh trái thuộc một người thứ hai vô hình (tay áo cắt ở mép khung, không nối thân); Huyền ngồi nền sau với cả hai tay buông riêng. Đọc thành 2 người trong xó bếp, tay FG quá khổ so thân nền. Brief khóa: tay cận của chính Huyền + nửa mặt xa mờ. | `REGEN_PACKET` (không đính ảnh lỗi làm ref layout; dựng lại từ brief: một người duy nhất, tay nối rõ vai/thân hoặc bỏ tay FG) |
| `SC13-KF03g.png` | DEF-2/6/7 | Cận hai người: nhẫn kim cương Tân đeo **ngón áp út** tay trái (khóa: ngón út), Huyền có **khuyên tai ngọc** (khóa: không trang sức), mắt Huyền cụp xuống thay vì mở thẳng khô lạnh không đáp; môi Tân chưa chạm má, đọc như thì thầm sát cột. | `REGEN_PACKET`/`EDIT_FROM_KF` từ master KF05a (giữ cột chia khung, sửa nhẫn út + bỏ khuyên + eyeline mở thẳng) |

### Minor (giữ, owner quyết)

| Take | DEF | Ghi chú |
|---|---|---|
| `KF04b` | DEF-7/4 | Kim lộ rõ mặt/thân ở cửa phải thay vì chỉ bóng dài đổ vào bếp; bóng lớn trên tường là của Huyền. Ý quyền lực vẫn đọc được. |
| `KF02b` | DEF-7 | Cha đứng nghiêng cầm giấy nhìn vào cửa, không quay lưng như brief; mẹ khuất tối đạt. |
| `KF02d` | DEF-1/6 | Chị già hơn khóa ~28–30 (đọc ~40+); tóc Huyền rối ướt bết mặt. |
| `KF02e` | DEF-2/8 | 1 vệt lệ đúng script nhưng tóc ướt rối tung, mắt/môi đỏ kiểu makeup hiện đại, da bóng nhẹ. |
| `KF02a` | DEF-7 | Huyền ngoái nhìn lại khi rời cổng (brief: không ngoảnh); cha nghiêng mặt không quay lưng hẳn. |
| `KF03b` | DEF-6 | Tóc dài bay rối mạnh giữa phố vắng không gió; áo dài đọc như váy liền, không thấy quần/slit. |
| `KF03c` | DEF-6/8 | Tóc rối ướt, môi đỏ makeup; tay nắm cổng đúng ngón. |
| `KF03d` | DEF-7 | Tân đứng pose catalog trên cầu thang nhìn máy, violon kẹp nách + vĩ buông; nhẫn út không đọc được. |
| `KF05c-v2` | DEF-6 | Đồng ý producer: sổ/bàn mờ, chữ không đọc được. Fix mặt bị cắt đã hết. |
| `KF05f` | DEF-6 | Đồng ý producer: tay giơ là tay phải không nhẫn, nhẫn út trái ngoài khung; mặt cắt tới cằm. |
| `KF05h` | DEF-8 | Cận mặt môi đỏ + má hồng makeup, tóc rối; đèn chùm góc trên méo. |
| `KF05o` | DEF-7/2 | Đứng frontal catalog giữa vệt sáng; áo dài lụa bóng ôm thân hơn "cũ giữ phẩm giá". |
| `KF06j` | DEF-8 | Ửng xấu hổ rõ thành má hồng + môi đỏ, hơn mức "rất nhẹ" producer ghi; brief có xin ửng nên giữ Minor. |
| `KF06l` | DEF-6 | Hai nhẫn dựng đứng cân bằng trên cạnh vành giữa sàn đá — vật lý khó tin, đọc như still-life sắp đặt. |
| `KF08b` | DEF-6 | Đồng ý producer: xé 1 tờ thành đôi thay vì 2 tờ nhận thực; trán/mắt trên bị cắt khung. |
| `KF08a` | DEF-6 | Đồng ý producer: nhẫn tiền cảnh rất nhỏ, chỉ 1 chiếc lóe rõ giữa mảnh giấy. |
| `KF07c` | DEF-6 | Đồng ý producer: cột báo nét giả chữ mờ không đọc thành từ (zoom xác nhận không chữ đọc được nên không Critical); ảnh vét trắng rõ. |
| `KF07h` | DEF-7 | Đồng ý producer: gần trùng bố cục master KF07a. |
| `KF09d` | DEF-6/8 | Đồng ý producer: áp phích/biển số nhà nền nét giả chữ; mặt bóng makeup nhẹ. |
| `KF09e` | DEF-7 | Nghiêng đầu cười mềm kiểu tạo dáng, yếu hơn "gật đầu cáo lui bình thản tuyệt đối". |
| `KF09i` | DEF-6 | Đồng ý producer: thêm 1 tờ giấy mở cạnh tờ gấp (brief 1 tờ). |
| `KF09k` | DEF-6 | Ngoài phong bì còn 1 tờ giấy rời trên bàn; giường đã dọn gọn khác KF09a kề trước (chăn xô lệch) — continuity phòng trống. |
| `KF10c` | DEF-6 | Xấp tiền đọc như đô-la Mỹ (vòng số + chân dung mờ), lệch tiền Đông Dương 1930; chữ/số không đọc rõ nên Minor. Tay chủ tiệm sần là tay già, chấp nhận. |
| `KF10h` | DEF-7 + BRIEF_FIX | Huyền hiện rõ trong ô cửa toa, trong khi DIR/LOCKED khóa "ô cửa trống không bóng người" nhưng INLINE lại ghi "Huyền mờ sau kính" — brief tự mâu thuẫn, cần visual-director chốt trước khi tính gen lại; đồng thời gần trùng bố cục master KF11a (producer đã ghi). |
| `KF12e` | DEF-7 | Đồng ý producer: Huyền chấm tối nhỏ giữa ngã tư, va ly khó đọc (đúng ý ẩn dụ). |

### PASS (50)

`KF01a, KF04a, KF04c, KF02f, KF02i-v2, KF03a, KF03f, KF05b, KF05e, KF05a, KF05j-v2, KF05l, KF05m, KF05q, KF05s-v2, KF05t, KF05u, KF06b, KF06c, KF06d, KF06f, KF06a, KF06h, KF06i, KF08d, KF07a, KF07d, KF07f, KF07i, KF09b, KF09h, KF09a, KF10d, KF10e, KF10f, KF10a, KF10i, KF11b, KF11c, KF11a, KF11e, KF11f, KF11h, KF11i, KF11k, KF11m, KF11n, KF12b, KF12d, KF12a` — đúng outfit theo ngữ cảnh (xó bếp áo cánh nâu búi thấp / biệt thự áo dài nâu sẫm / tàu măng tô than + áo dài xám), anti-stage FG/MG/BG đủ, tay macro KF06a/h/f, KF08b, KF09i đúng ngón, không chữ đọc được/watermark, da mặt/tay nhìn chung mịn matte, impasto ở nền/vải/gỗ.

### v2 regression gate (4 khung)

- `KF02i-v2` PASS — Fix: hết giấy cầm sớm; Intent: góc cao bếp nhỏ/Huyền bé giữ nguyên.
- `KF05c-v2` Minor — Fix: mặt đủ đầu; Intent: thoái thác cạnh bàn đá giữ, chỉ sổ mờ.
- `KF05j-v2` PASS — Fix: hết trùng master KF05a (reverse OTS vai Tân, Huyền cửa sổ lạnh); Intent: tương phản ấm–lạnh giữ.
- `KF05s-v2` PASS — Fix: hết trùng master; Intent: nhún vai thừa nhận nhẹ, Huyền rìa phải gần hơn.

### Systemic (≥2 khung, route visual-director/producer, không gen mù lặp)

1. **DEF-6 tóc Huyền rối/ướt bay** ở loạt tóc dài (KF02d/e, KF03b/c, KF05h/o, KF09b/d, KF10e, KF11c/e/m, KF12d): brief "tóc đen dài qua vai" nhưng render thành tóc ướt rối tung kể cả trong nhà/phố vắng — lệch phẩm giá + continuity với búi gọn xó bếp. Minor từng khung, nhưng là drift hệ thống của ref tóc.
2. **DEF-8 makeup cận mặt** (KF02e, KF03c, KF05h, KF06j, KF09d): môi đỏ/má hồng/mắt đỏ ở CU, trái khóa mặt tự nhiên mắt khô.
3. **DEF-2 áo dài bóng ôm** (KF03b/f, KF05o/t, KF09b): lụa bóng sát thân, ít thấy quần trắng/đen dưới tà — đọc gần váy dạ hội hiện đại hơn áo dài cũ.
4. **DEF-6 nhẫn út Tân trôi ngón/khuất** (KF03d/f/g, KF05f): chỉ KF05c-v2/KF05m/KF05q đọc rõ nhẫn tay trái; khung cận KF03g sai ngón (Major trên).
5. **DEF-7 trùng bố cục kề nhịp**: KF07a≈KF07h, KF10h≈KF11a (EDIT_FROM_KF KF06a≈KF06h và phòng KF09a≈KF09k là chủ ý, không tính lỗi).

---

## Review độc lập image-qa — v2 của 2 Major (2026-12-29, agent riêng không producer)

> Soi lạnh `SC13-KF02g-v2.png` + `SC13-KF03g-v2.png` (đều 1920×1080) full-size, đối chiếu v1 tương ứng, brief `subframes/SC13-15.md` và khóa đầu log (Huyền ref-08 20–22; xó bếp áo cánh nâu búi thấp không trang sức; biệt thự áo dài nâu sẫm không trang sức; Tân vét trắng, nhẫn kim cương **ngón út tay trái**). Zoom crop tay/mặt cả hai khung. Chấm DEF-1..8 + Fix Check + Director-Intent Regression Check. **Không gen, không sửa 06, không commit.** Internal QA không phải owner duyệt.

**Verdict vòng này: REVISE 1 FRAME — PASS 0 / Minor 1 / Major 1 / Critical 0.** Nếu thay v2 vào timeline: tổng SC-13 thành **PASS 50 / Minor 26 / Major 1 / Critical 0** (KF02g hết Major; KF03g vẫn chặn).

| Take | QA | DEF | Fix Check | Director-Intent Regression Check | Fix route |
|---|---|---|---|---|---|
| `SC13-KF02g-v2.png` | **Minor** | DEF-3/7 (+DEF-2 nhẹ) | **Đạt lỗi chính:** hết tay tiền cảnh của người thứ hai vô hình — một Huyền duy nhất, cánh tay nối rõ vai/thân áo cánh nâu, bàn tay đặt lặng trên bàn gỗ, đèn dầu lạc FG trái, búi thấp, không nhẫn/trang sức. | Subtext bấu víu hy vọng giữ: mắt mở nhìn xa về phía đèn/khoảng tối trái, người cứng yên; quyền lực không đổi (một mình xó bếp); withhold giữ (profile, không lộ toàn cảnh); eyeline xa xăm đúng; trang phục/trạng thái đúng xó bếp; nhịp kề KF02f→KF02i không vỡ. **Lệch phụ:** khung rộng/profile mặt nét thay vì CU tay + nửa mặt xa mờ như brief, đèn bị cắt mép trái; zoom tay thấy ngón dính nhau, ngón cái không đọc rõ và cẳng tay xa phía sau nhập vào tay chính (không đủ rõ 5 ngón LOCKED, nhưng tay không còn là macro nên không chặn); tay áo ngắn có diềm nhún hơi lạ so áo cánh thô. Da mặt/tay mịn matte, impasto ở vải/bàn/nền, light split đèn vàng–bóng lạnh đạt, negative space tối lớn giữ điện ảnh. | `ACCEPT_MINOR` — đủ điều kiện owner visual lock; owner quyết giữ hay gen lại vì tay/framing |
| `SC13-KF03g-v2.png` | **Major** | DEF-2/6/7 (+DEF-1/8 nhẹ) | **Chưa đạt trọn:** khuyên tai ngọc đã bỏ ✓; môi Tân đã chạm má thành nụ hôn xã giao ✓; nhẫn đã rời ngón áp út về **ngón út** ✓ — nhưng zoom tay cho thấy đó là **tay phải**, không phải tay trái như khóa: cổ tay trái khung/ngón hướng phải, mu tay úp, ngón út đeo nhẫn ở phía gần máy (dưới cùng), ngón cái khuất phía xa; tay này nối vai gần máy của Tân đang quay profile sang phải. (V1 cũng là tay gần máy này — ghi “tay trái” ở vòng trước là chưa soi giải phẫu; vòng này sửa lại.) | Subtext lệch một phần: Huyền cứng người, miệng khép, không đáp ✓ và áo dài nâu sẫm/vét trắng/violon FG/cột–đèn chùm BG giữ; nhưng **eyeline sai khóa** — mắt mở to, con ngươi liếc ngược sang Tân thay vì mở thẳng khô lạnh hướng ra khoảng trống, đọc thành sững/ngạc nhiên nhìn hắn hơn là lạnh lùng không đáp; khung siết gần hơn MS brief, Huyền gần frontal nhìn máy, mặt trẻ/mịn kiểu doll hơn ref 20–22 và Tân trẻ hơn khóa 32–36 (nhẹ, không tự chặn). Withhold 0 gợi dục giữ ở mức hôn má xã giao, nhưng crop cận + liếc mắt làm khoảnh khắc thân mật hơn ý “ghé chơi vô tâm”. Nhịp kề KF03f (lưng thẳng lắng nghe) → KF03h reframe mắt sững lạnh sẽ kế thừa eyeline liếc này. | `REGEN_PACKET` (hoặc `EDIT_FROM_KF` dựng mới từ master, **không đính v2 làm ref layout**): giữ hôn chạm má + không khuyên + violon FG; bắt buộc nhẫn — nếu hiện trong khung — ở **ngón út tay trái đúng giải phẫu** (kiểm phía ngón cái/ngón út khi úp tay, không chỉ đếm ngón); con ngươi Huyền hướng thẳng ra khoảng trống/quá máy, không liếc Tân, mắt khô không mở to ngạc nhiên |

### Kết luận handoff

- `SC13-KF02g-v2.png`: **Minor, eligible for Owner visual lock** (thay v1 Major; v1 giữ trên đĩa, không vào timeline).
- `SC13-KF03g-v2.png`: **Major, chưa timeline-ready** (v1 cũng không dùng). Cần gen lại theo route trên rồi image-qa độc lập chấm lại Fix + Regression; không tự gen trong vòng này.
- Systemic: nhẫn út Tân vẫn là điểm trôi lặp (đã ghi ở mục systemic vòng trước) — producer cần khóa kiểm giải phẫu tay trái/phải trong packet, không chỉ ghi “ngón út”.

## Review độc lập image-qa — SC13-KF03g-v4 (2026-12-29, agent riêng không producer)

> Soi lạnh `SC13-KF03g-v4.png` (1920×1080) full-size + zoom crop mặt/tay, đối chiếu v2, brief `subframes/SC13-15.md` dòng `SC13-KF03g` (MS, neo: nụ hôn xã giao lạnh lẽo; Tân ~32–36 vét trắng nhẫn kim cương ngón út tay trái, vừa hạ violon đặt xuống bàn; Huyền áo dài lụa nâu sẫm cũ, tóc đen dài qua vai, không trang sức, mắt mở thẳng khô lạnh hướng chéo ra khoảng trống, cứng người không đáp; khóa đầu log: Huyền ref-08 20–22) và khóa DEF-1..8. **Không gen, không sửa 06, không commit.** Internal QA không phải owner duyệt. V3 trên đĩa chưa có mục log riêng — vòng này chỉ chấm v4 theo task, không chấm v3.

**Verdict vòng này: REVISE 1 FRAME — PASS 0 / Minor 0 / Major 1 / Critical 0.** V4 chưa thay được vào timeline; tổng SC-13 giữ nguyên như vòng v2: **PASS 50 / Minor 26 / Major 1 / Critical 0** (KF03g vẫn chặn; KF03h/KF03i reframe/HOLD kế thừa từ KF03g cũng chưa chốt theo).

| Take | QA | DEF | Fix Check | Director-Intent Regression Check | Fix route |
|---|---|---|---|---|---|
| `SC13-KF03g-v4.png` | **Major** | DEF-7/6 (+DEF-1/8 nhẹ) | **Sửa được 3 lỗi v2, nhưng mất neo chính:** khuyên tai đã bỏ ✓ (tai phải lộ rõ, không trang sức); eyeline đã hết liếc Tân ✓ — mắt mở khô, con ngươi hướng chéo ra khoảng trống trái khung, miệng khép, không mở to ngạc nhiên; nhẫn kim cương ở **ngón út tay trái đúng giải phẫu** ✓ (zoom tay: mu tay hướng máy, ngón cái phía trên sau cần đàn, út đeo nhẫn dưới cùng, 5 ngón đọc rõ). **Nhưng môi Tân không chạm má:** miệng khép hờ, mũi/chóp mặt chạm thái dương–tóc Huyền, đọc như rúc đầu/thì thầm tình tứ từ phía sau chứ không phải nụ hôn xã giao đặt lên má như neo brief (v2 đã có môi chạm má; v1 từng bị Major một phần vì đúng lỗi này). | Subtext lệch: Huyền cứng người, không đáp, áo dài nâu sẫm/tóc dài và Tân vét trắng giữ ✓, cột trái–đèn chùm BG ấm giữ ✓; nhưng quyền lực/withhold trượt — Tân áp sát sau lưng, mặt kề thái dương, Huyền gần frontal nhìn máy thành chân dung cặp đôi, khoảnh khắc thân mật/lãng mạn hơn ý “ghé chơi vô tâm, hôn xã giao lạnh” và chạm khóa **0 gợi dục** ở mức đọc cảm xúc. **Prop continuity sai:** violon còn bị Tân cầm dựng bằng cần đàn ở tay trái, chưa hạ đặt xuống bàn như brief (FG phải là thân đàn đặt xuống bàn mờ); không thấy mép bàn đàn. Lệch phụ không tự chặn: mặt Huyền trẻ/mịn kiểu doll hơn ref 20–22, tóc sợi ướt/bết trước trán; Tân trẻ hơn khóa 32–36; da mịn matte, impasto ở vải/cột/nền, không text/watermark, light split ấm đạt. Nhịp kề KF03f → KF03h reframe “mắt sững lạnh” sẽ kế thừa bố cục rúc thái dương này thay vì hôn má. | `REGEN_PACKET` (hoặc `EDIT_FROM_KF` dựng mới từ master, **không đính v4 làm ref layout**): giữ 3 điểm đã sửa (không khuyên + eyeline thẳng khô ra khoảng trống + nhẫn út tay trái đúng giải phẫu); bắt buộc môi Tân **chạm rõ lên má** Huyền thành hôn xã giao lạnh, đầu không rúc thái dương/tóc, không áp sát sau lưng kiểu cặp đôi; violon đã đặt xuống bàn làm FG mờ, tay Tân không còn cầm dựng cần đàn |

### Kết luận handoff

- `SC13-KF03g-v4.png`: **Major, chưa timeline-ready** (v1/v2 cũng không dùng; v3 chưa chấm). Cần gen lại theo route trên rồi image-qa độc lập chấm lại Fix + Regression; không tự gen trong vòng này.
- Systemic: KF03g đã 3 vòng liên tiếp trượt neo hôn-má/eyeline/nhẫn theo kiểu đổi lỗi (v1 nhẫn áp út + khuyên + cụp mắt + môi chưa chạm; v2 nhẫn tay phải + liếc Tân; v4 môi không chạm + violon chưa đặt) — producer nên khóa cả 4 điểm trong một packet kiểm tra trước khi trình QA, thay vì sửa từng lỗi một.

## Review độc lập image-qa — SC13-KF03g-v5 (2026-12-29, agent riêng không producer)

> Soi lạnh `SC13-KF03g-v5.png` (1920×1080) full-size + zoom crop mặt/tay, đối chiếu v4/v2, brief `subframes/SC13-15.md` dòng `SC13-KF03g` (MS, neo: nụ hôn xã giao lạnh lẽo; Tân ~32–36 vét trắng nhẫn kim cương ngón út tay trái, vừa hạ violon đặt xuống bàn; Huyền áo dài lụa nâu sẫm cũ, tóc đen dài qua vai, không trang sức, mắt mở thẳng khô lạnh hướng chéo ra khoảng trống, cứng người không đáp; khóa đầu log: Huyền ref-08 20–22) và khóa DEF-1..8. **Không gen, không sửa 06, không commit.** Internal QA không phải owner duyệt. V3 trên đĩa vẫn chưa có mục log riêng — vòng này chỉ chấm v5 theo task.

**Verdict vòng này: ACCEPT_MINOR — PASS 0 / Minor 1 / Major 0 / Critical 0.** V5 đủ điều kiện thay vào timeline chờ owner visual lock; nếu thay, tổng SC-13 thành **PASS 50 / Minor 27 / Major 0 / Critical 0** (KF03g hết chặn; KF03h/KF03i reframe/HOLD kế thừa từ KF03g chốt theo v5).

| Take | QA | DEF | Fix Check | Director-Intent Regression Check | Fix route |
|---|---|---|---|---|---|
| `SC13-KF03g-v5.png` | **Minor** | DEF-1/7/8 nhẹ | **Đạt cả 4 điểm từng trượt:** (1) môi Tân chạm má Huyền thành hôn xã giao đọc rõ ở full-size — profile áp má, không còn rúc thái dương/tóc như v4 (mũi cũng chạm má, tự nhiên khi hôn má); (2) không khuyên/trang sức — tai phải Huyền lộ rõ, trống ✓; (3) eyeline hết liếc Tân như v2 — mắt mở khô, con ngươi hướng thẳng ra phía máy/khoảng trống, miệng khép, không mở to ngạc nhiên, không khép mắt hưởng ứng ✓; (4) nhẫn kim cương ở **ngón út tay trái đúng giải phẫu** ✓ — zoom tay: mu tay úp trên bàn, cổ tay trên-trái, ngón cái phía phải khung, út đeo nhẫn ngoài cùng phía trái, đủ 5 ngón đọc rõ, tay nối tay áo vét trắng gần máy. **Prop continuity sửa:** violon + vĩ đã đặt nằm trên bàn FG phải, tay Tân đặt phẳng trên mặt bàn, không còn cầm dựng cần đàn như v4 ✓. | Subtext giữ: Huyền cứng thẳng, không đáp, lạnh lùng trước nụ hôn vô tâm; quyền lực/withhold đúng — Tân ghé hôn xã giao, Huyền không hưởng ứng, **0 gợi dục**; trang phục/trạng thái đúng khóa (Tân vét trắng, Huyền áo dài nâu sẫm tóc dài qua vai, không trang sức); Z-depth có bàn/violon FG → hai người MG → cột cẩm thạch/rèm/đèn chùm BG ấm, light split đèn chùm trên vai vét trắng, eye path violon → hôn má → mắt lạnh; nhịp kề KF03f → KF03h/KF03i reframe mắt sững lạnh kế thừa được. **Lệch phụ không chặn:** Huyền gần frontal nhìn thẳng máy hơn hướng chéo khoảng trống, mặt trẻ/mịn kiểu doll hơn ref 20–22, tóc bay sợi trước trán; Tân trẻ/đẹp hơn khóa 32–36 mặt thường; bàn tay FG hơi lớn/dài, da tay bóng gân hơn matte, nhẫn cụm kim cương hơi to; cần đàn cắt mép phải khung. Da mặt mịn matte, impasto ở vải/rèm/cột/nền, không text/watermark/UI. | `ACCEPT_MINOR` — đủ điều kiện owner visual lock; owner quyết giữ hay gen lại vì mặt trẻ/frontal/tay FG |

### Kết luận handoff

- `SC13-KF03g-v5.png`: **Minor, eligible for Owner visual lock** (thay v1/v2/v4 Major; các bản cũ giữ trên đĩa, không vào timeline; v3 chưa chấm).
- Systemic: chuỗi đổi lỗi KF03g (v1 nhẫn áp út + khuyên + cụp mắt + môi chưa chạm; v2 nhẫn tay phải + liếc Tân; v4 môi không chạm + violon chưa đặt) đã khép ở v5 khi cả 4 khóa được giữ cùng lúc — packet kiểm 4 điểm trước khi trình QA có hiệu quả, giữ cho các khung cận nhẫn/eyeline sau.

## Gen lại REGEN_PACKET + rà chiều cao SC13–15 (2026-12-29, producer — chờ QA độc lập)

> Producer gen lại fresh từ brief `subframes/SC13-15.md` + ref-08 (Huyền 20–21 trẻ) + anchor Tân/`huyen-outfits-missing.png` + style BP-06 đúng sáng, **không đính ảnh fail** làm ref. Producer tự soi để loại lỗi rõ, **không tự chấm PASS** (Constitution §1). Chưa owner duyệt, chưa commit/push. Take `06` đã trỏ file mới; bản cũ giữ trên đĩa ngoài timeline.

- `SC13-KF12a-v2.png` (2048×1152, Hero ga Sài Gòn): owner chốt tuổi/mặt bản cũ hợp, chỉ Huyền cao hơn người khác. KEEP Hero 3 lớp FG khách lướt/MG Huyền ôm va ly/BG phố rộng, măng tô than + va ly da nâu, mặt trẻ ref-08 → CHANGE chiều cao cân đối: Huyền thấp hơn nam giới cùng mặt phẳng, đầu dưới vành mũ người bên cạnh. Producer soi: chiều cao đã cân đối; dáng đọc hơi đang bước thay vì đứng sững — QA độc lập chấm.
- `SC13-KF03g-v6.png` (1920×1080): KEEP hôn xã giao lạnh, violon đặt bàn, nhẫn út tay trái, eyeline khô ra khoảng trống, 0 gợi dục → CHANGE hết kịch frontal: POV chéo thấp cạnh bàn, violon FG occlusion, Huyền 3/4 quay đi, mặt trẻ thách thức. Producer soi: môi Tân sát má/thái dương, độ chạm má chưa thật rõ — QA độc lập chấm kỹ neo hôn má + nhẫn.
- `SC13-KF05s-v3.png` (1920×1080): KEEP nhún vai thừa nhận hờ hững, Huyền phẳng lạnh → CHANGE hết sân khấu dàn ngang: góc chéo qua lưng ghế bành FG occlusion, hai người lệch trục Z, tay Tân thấp không xòe diễn. Producer soi: nhún vai đọc rất nhẹ/gần như ngả ghế hờ hững — QA độc lập chấm.
- `SC13-KF05o-v2.png` (1920×1080): KEEP nói thẳng việc vỡ lở, dải nắng xiên, eyeline khóa Tân ngoài khung → CHANGE hết catalog frontal áp tường: OTS vai Tân FG occlusion, Huyền 3/4 giữa phòng, tay vịn ghế + tay giữ tà áo dài. Chờ QA độc lập.

### Rà chiều cao tương đối Huyền toàn SC13–15 (151 take trong `06`)

- Rà contact sheet toàn bộ 77 take SC-13 + 40 take SC-14 + 34 take SC-15, zoom kiểm các khung đông người/phố/ga: `SC13-KF02a/KF09b/KF10e/KF12e`, `SC15-KF04a/KF07b/KF08a`.
- Kết luận producer: chỉ `SC13-KF12a` cao bất thường thật (nam giới cùng mặt phẳng thấp hơn rõ) → đã gen lại `v2` ở trên. Các khung còn lại Huyền lớn hơn do đứng tiền cảnh/gần máy hơn người xung quanh (chân thấp hơn trong khung, người so sánh ở sâu hơn) hoặc người đối diện vốn thấp đậm (bà ấm/chủ khách sạn) — không gen lại. QA độc lập/owner có thể bác kết luận này, nhất là `SC15-KF04a/KF07b` (phố đông, Huyền tiền cảnh đọc cao) và `SC13-KF09b` (người trong cửa nhỏ hơn).

## Review độc lập image-qa — 4 frame REGEN_PACKET SC13 (2026-12-29, agent riêng không producer)

> Soi lạnh full-size + zoom crop mặt/tay, đối chiếu brief `subframes/SC13-15.md` (`SC13-KF12a/KF03g/KF05s/KF05o`) và Intent-Lock Diff mục producer ngay trên. **Không gen, không sửa `06`, không commit.** Internal QA không phải owner duyệt.

**Verdict đợt này: PASS 1 / Minor 2 / Major 1 / Critical 0.** `KF03g-v6` **Major — không đủ điều kiện thay `KF03g-v5` (Minor, đã chấm ở mục trên)**; 3 frame còn lại đủ điều kiện owner visual lock.

| Take | QA | Fix Check (ý đồ đợt gen) | Director-Intent Regression Check | Fix route |
|---|---|---|---|---|
| `SC13-KF12a-v2.png` (2048×1152) | **PASS** | **Đạt cả hai:** mặt Huyền trẻ ref-08 giữ nguyên (oval thách thức, mắt khô lạc lõng nhìn lệch tìm hướng); chiều cao hết bất thường — nam vét đen bên phải cùng mặt phẳng cao hơn rõ, nam áo trắng bên trái cao hơn nhẹ, hai phụ nữ nón lá phía sau tương đương/thấp hơn, đầu Huyền dưới vành mũ người bên cạnh. | Hero 2.5D 3 lớp tách sạch: FG hai nón lá mờ lướt hai mép → MG Huyền măng tô than khoác áo dài xám sờn, va ly da nâu nhỏ, chân chụm đứng sững (không đọc đang bước) → BG phố Sài Gòn nắng ẩm, xe kéo, cột sắt mái ga; 0 chữ biển; mọi người lướt qua không nhìn cô. Lệch phụ không chặn: tóc dài rối hơi ướt, tà áo dài xám tả hơi rách hơn "sờn", FG nón hai bên hơi đối xứng nhưng đọc occlusion tự nhiên. | `ACCEPT` — owner visual lock |
| `SC13-KF03g-v6.png` (1920×1080) | **Major** | Hết kịch frontal thật: POV chéo cạnh bàn, violon+vĩ FG đặt nằm trên bàn, Huyền 3/4 quay đi, mặt trẻ thách thức, eyeline khô ra khoảng trống không đáp, 0 gợi dục, áo dài nâu sẫm, không khuyên. **Nhưng hai khóa cứng cùng trượt:** (1) **môi Tân chưa chạm má** — zoom mặt: mũi/môi sát thái dương–tóc, môi hé như sắp hôn/thì thầm vào tóc, neo "hôn xã giao lên má" không đọc được (đúng lỗi từng khiến v4 Major); (2) **nhẫn không ở ngón út tay trái** — zoom tay trên bàn: nhẫn kim cương nằm trên ngón dài thứ hai từ dưới, không phải ngón út (đúng lỗi từng khiến v1/v2 Major). | Subtext lạnh/không đáp giữ, Z-depth bàn-violon FG → hai người MG → cột cẩm thạch/rèm/đèn chùm BG, light split vai vét trắng đúng brief — nhưng regression ở chính neo sự kiện + khóa nhẫn khiến frame không thay được v5, dù điện ảnh hơn v5. Tân trẻ/đẹp hơn khóa 32–36 mặt thường (phụ). | `REGEN` nếu muốn bỏ frontal của v5: khóa cứng trong một packet cả 3 điểm — môi chạm rõ gò má (không thái dương/tóc) + nhẫn ngón út tay trái đọc được ở full-size + giữ POV chéo/Huyền 3/4 của v6. Không thì giữ `KF03g-v5` Minor trong timeline. Owner chốt |
| `SC13-KF05s-v3.png` (1920×1080) | **Minor** | Hết sân khấu dàn ngang thật: góc chéo qua lưng ghế bành FG occlusion trái, Tân MG ngả ghế trong mảng đèn ấm, Huyền BG phải sâu hơn cạnh cửa sổ mảng lạnh, hai người lệch trục Z rõ, tay Tân thấp không xòe diễn. **Neo nhún vai đọc rất yếu/gần như mất** — vai ngang thư giãn, chỉ còn ngả ghế hờ hững + mặt thản nhiên nhìn lướt; subtext "thừa nhận nhẹ tênh như nói chuyện thời tiết" vẫn đọc được qua tư thế/ánh sáng, nhưng cử chỉ nhún vai literal không có. | Tương phản ấm–lạnh, Huyền phẳng lạnh tay chắp bất động, eye path ghế FG → Tân → Huyền xa đúng brief; vét trắng/áo dài nâu sẫm/tóc dài đúng khóa. Lệch phụ: nhẫn tay trái trên gối nằm ngón áp út thay vì ngón út (nhỏ ở full-size, không macro); mặt Huyền xa nhỏ, dáng hơi frontal nhưng được depth cứu; Tân trẻ/đẹp hơn mặt thường. | `ACCEPT_MINOR` — owner chốt: giữ v3 vì điện ảnh/depth, hay regen khóa một vai nhún lên rõ mà vẫn giữ bố cục lệch Z này |
| `SC13-KF05o-v2.png` (1920×1080) | **Minor** | Hết catalog frontal áp tường thật: OTS vai/đầu Tân FG occlusion trái, Huyền 3/4 giữa phòng, một tay vịn lưng ghế một tay giữ tà áo dài, dải nắng xiên qua cửa chớp cắt đúng mặt/mắt, eyeline khóa về phía Tân ngoài khung, miệng hé như đang nói thẳng việc vỡ lở, violon FG dưới khung. | Mặt trẻ thách thức, cằm giữ tự trọng, áo dài lụa nâu sẫm, light split nửa mặt sáng matte/nửa râm đúng brief, tay/ngón đúng giải phẫu. Lệch phụ: **khuyên tai ngọc trai nhỏ rõ ở tai trái Huyền — trái khóa "không trang sức"** (nhỏ, không phá subtext); tóc sợi rối bay trước trán, môi hơi đỏ như makeup nhẹ. | `ACCEPT_MINOR` — owner chốt giữ, hay xử lý khuyên tai nếu khóa không-trang-sức là tuyệt đối |

### Kết luận handoff

- Đủ điều kiện owner visual lock: `SC13-KF12a-v2` PASS, `SC13-KF05s-v3` Minor (nhún vai yếu), `SC13-KF05o-v2` Minor (khuyên tai).
- **Chặn: `SC13-KF03g-v6` Major** (môi chưa chạm má + nhẫn sai ngón) — không thay `KF03g-v5`; `KF03h/KF03i` reframe/HOLD vẫn kế thừa theo bản KF03g được owner chốt cuối cùng.
- Systemic: tóc Huyền sợi rối/ướt xuất hiện cả 4 frame — chưa tới mức chặn từng frame, owner soi tính nhất quán khi lock cả set.

## Gen lại REGEN_PACKET SC13-KF03g-v7 + SC13-KF01a-v2 (2026-12-29, producer — chờ QA độc lập)

> Producer gen lại fresh từ brief `subframes/SC13-15.md` + ref-08 (Huyền trẻ) + anchor Tân (chỉ KF03g) + style BP-06 nội thất ấm, **không đính ảnh fail** (KF03g-v6 / KF01a v1) làm ref. Producer tự soi full-size để loại lỗi rõ, **không tự chấm PASS** (Constitution §1). Chưa owner duyệt, chưa commit/push. Take `06` đã trỏ file mới; bản cũ giữ trên đĩa ngoài timeline. KF01b reframe + KF03h/KF03i reframe/HOLD kế thừa theo bản được chốt cuối cùng.

- `SC13-KF03g-v7.png` (1920×1080): KEEP POV chéo cạnh bàn hết kịch frontal, violon đặt bàn FG occlusion, Huyền 3/4 áo dài nâu sẫm không trang sức mặt trẻ ref-08, eyeline khô không đáp, hôn xã giao lạnh 0 gợi dục → CHANGE theo QA Major v6: môi Tân chu chạm rõ lên má Huyền (không thái dương/tóc, không hở), nhẫn kim cương ở ngón út tay trái (ngón ngắn nhất ngoài cùng, tách khỏi ngón áp út, đọc được full-size). Producer soi: hai khóa cứng đọc được; môi chu hơi rõ kiểu hôn xã giao và eyeline Huyền hướng chéo trái — QA độc lập chấm kỹ neo hôn má/nhẫn/eyeline + regression.
- `SC13-KF01a-v2.png` (2048×1152, MASTER_KF): KEEP Intent-Lock brief — subtext rơi xuống mâm thấp người hầu, xó bếp hẹp đêm đèn dầu lạc, Huyền áo cánh nâu + quần đen búi thấp không trang sức mặt trẻ ref-08, mâm thấp/đèn dầu/giường đơn/cửa sau, cấm xếp ngang trục X → CHANGE hết kịch 3 người 1 tư thế: ba tư thế/cao độ/mặt phẳng khác hẳn — thằng xe FG phải lưng 3/4 ngồi xổm với tay đặt đĩa (occlusion góc khung), Huyền MG ngồi thẳng ghế thấp chén cơm đặt yên trong lòng, đũa gác ngang miệng chén, tay kia phẳng trên gối, mắt khô nhìn xuống không ăn; vú già BG trái đứng khom múc muôi từ nồi, bị cột bếp/chạn bát che một phần. Depth FG nồi đất → MG Huyền/mâm/đèn → BG giường đơn/cửa sau ám khói. Producer soi: 3 tư thế phân biệt rõ; mắt Huyền cụp gần khép và đèn phụ BG phải nhỏ — QA độc lập chấm.

## Review độc lập image-qa — SC13-KF01a-v2 + SC13-KF03g-v7 (2026-12-29, agent riêng không producer)

> Soi lạnh full-size + zoom crop mặt/tay, đối chiếu brief `subframes/SC13-15.md` (`SC13-KF01a` MASTER_KF xó bếp/mâm thấp; `SC13-KF03g` hôn xã giao lạnh, nhẫn kim cương ngón út tay trái, eyeline khô không đáp, 0 gợi dục) và Intent-Lock mục producer ngay trên; đối chiếu KF01a v1 + KF03g-v5. **Không gen, không sửa `06`, không commit.** Internal QA không phải owner duyệt.

**Verdict đợt này: PASS 0 / Minor 2 / Major 0 / Critical 0.** Cả hai đủ điều kiện owner visual lock; KF01b reframe kế thừa KF01a-v2, KF03h/KF03i reframe/HOLD kế thừa KF03g-v7 nếu owner chốt.

| Take | QA | Fix Check (ý đồ đợt gen) | Director-Intent Regression Check | Fix route |
|---|---|---|---|---|
| `SC13-KF01a-v2.png` (2048×1152) | **Minor** | **Hết kịch 3 người 1 tư thế thật:** ba cao độ/mặt phẳng/tư thế khác hẳn — vú già BG trái đứng khom múc muôi từ nồi bốc khói, bị cột bếp/chạn cắt khung; Huyền MG ngồi thẳng ghế thấp, chén cơm yên trong lòng, đũa gác ngang miệng chén, tay kia phẳng trên gối, không ăn; thằng xe FG phải lưng 3/4 ngồi xổm với tay đặt đĩa nhỏ lên mâm, occlusion góc khung. Không còn ba người cùng cúi ăn như v1, không xếp ngang trục X. | Subtext rơi xuống mâm người hầu đọc rõ: FG nồi đất/mâm thấp/đèn dầu lạc → MG Huyền áo cánh nâu + quần đen, búi thấp, không trang sức, mặt trẻ phẩm giá → BG giường đơn/chăn gấp/cửa sau ám khói; light split đèn dầu vàng yếu trên mặt/mâm, tường chìm nâu đen; eye path nồi/vú già → Huyền → mâm/đèn/thằng xe. Tay/ngón/chén/đũa đúng giải phẫu, da mịn matte, impasto ở vải/gỗ/tường, 0 chữ/watermark. **Lệch phụ không chặn:** mắt Huyền cụp gần khép hơn "mắt khô nhìn xuống chén" (vẫn đọc nuốt nhục/không ăn, chưa thành ngủ); đèn phụ nhỏ BG phải cạnh cửa là nguồn sáng thứ hai ngoài brief; Huyền sạch/đẹp hơn người hầu quanh cô — đúng phẩm giá nhưng hơi tách lớp. | `ACCEPT_MINOR` — owner visual lock; owner quyết mắt cụp/đèn phụ có cần gen lại không |
| `SC13-KF03g-v7.png` (1920×1080) | **Minor** | **Đạt cả hai khóa cứng từng khiến v6 Major:** (1) **môi Tân chạm rõ lên má Huyền** — zoom mặt: môi chu áp trực tiếp gò má cạnh mũi, không thái dương/tóc, không hở, đọc được ở full-size; (2) **nhẫn kim cương ở ngón út tay trái đúng giải phẫu** — zoom tay úp trên bàn: ngón cái phía phải khung, nhẫn trên ngón ngắn nhất ngoài cùng phía trái, tách rõ khỏi ngón áp út, đủ 5 ngón, tay nối tay áo vét trắng. Hết kịch frontal: POV chéo cạnh bàn, thân Tân nghiêng chéo, violon+vĩ đặt nằm FG phải occlusion, Huyền 3/4. | Subtext giữ: hôn xã giao lạnh vô tâm, Huyền cứng thẳng không đáp, **0 gợi dục**; eyeline mắt mở khô hướng chéo ra khoảng trống phía trái, không liếc Tân, không khép hưởng ứng; Huyền áo dài lụa nâu sẫm, tóc đen dài qua vai, tai lộ không khuyên/trang sức, mặt trẻ; Tân vét trắng; Z-depth bàn/violon FG → hai người MG → cột cẩm thạch/rèm/đèn chùm BG, light split vai vét trắng + nửa mặt Huyền. **Lệch phụ không chặn:** môi chu hơi rõ/kiểu hôn xã giao diễn hơn v5 (chưa thành hoạt hình, nhưng là điểm owner soi gu "kịch"); tóc Huyền sợi rối/ướt trước trán, môi hơi đỏ; tay FG hơi lớn, cụm kim cương hơi to; Tân vẫn trẻ/đẹp hơn khóa 32–36 mặt thường. | `ACCEPT_MINOR` — đủ điều kiện thay KF03g-v5 (Minor) trong timeline chờ owner visual lock; owner chốt giữ v7 điện ảnh/môi chu rõ hay v5 frontal/môi kín đáo |

### Kết luận handoff

- `SC13-KF01a-v2`: **Minor, eligible for Owner visual lock** (hết 3-người-1-tư thế; mắt cụp + đèn phụ là lệch phụ).
- `SC13-KF03g-v7`: **Minor, eligible for Owner visual lock** (môi chạm má + nhẫn út tay trái đều đạt, hết frontal; môi chu hơi diễn là lệch gu cho owner chốt so với v5).
- Không còn Major chặn ở hai neo này; chưa owner duyệt, chưa commit/push.

- **Owner chọn bản cũ 2026-12-29:** take `SC13-KF12a` trả về `SC13-KF12a.png`; `SC13-KF12a-v2.png` ngoài timeline, không dùng, giữ file không xóa.

## Owner chê biểu cảm hài KF03g-v7 — gen v8..v12 + QA độc lập (2026-12-29)
- Owner: v7 biểu cảm hài quá, tinh tế điện ảnh lên. Intent-Lock giữ hôn xã giao lạnh/Huyền cứng mắt khô/nhẫn út trái/violon FG.
- v8 QA độc lập Major: hết chu môi nhưng môi rúc tóc/thái dương, nhẫn tay phải.
- v9 QA Major: môi cạnh tai, nhẫn áp út.
- v10 producer tự check Major: môi dừng trước tóc, thumb không rõ.
- v11 QA độc lập Major: biểu cảm tinh tế đạt, nhẫn út trái đạt, nhưng mũi chạm má thay môi, môi còn hở.
- v12 producer self-check FAIL: inpaint + regen vẫn mũi chạm/môi hở. Model bias cứng góc này.
- Chưa bản nào thay v7 về mặt khóa môi chạm má; v11 là bản tinh tế nhất chờ owner mắt chốt giữ hay đổi staging/crop-inpaint. Chưa commit/push.

## Producer gen FRESH KF03g-v13 — đổi hẳn góc máy, 4 lớp (2026-12-29)
- Owner chốt: đừng bị neo, gen 1 ảnh khác, góc máy KHÁC HẲN v1–v12 (bỏ POV chéo cạnh bàn violon FG phải v7/v11), đủ 4 lớp, môi chạm má tinh tế điện ảnh, tuyệt đối không chu môi hài/diễn.
- Intent-Lock KEEP: Tân hạ violon hôn xã giao lạnh lên má, Huyền cứng người mắt khô không đáp, 0 gợi dục; Tân vét trắng nhẫn kim cương ngón út tay trái mặt thường 32–36; Huyền áo dài lụa nâu sẫm cũ, tóc đen dài qua vai, không trang sức, mặt ref-08 trẻ ~20–22. CHANGE: góc máy mới + biểu cảm tinh tế.
- Cách gen: REGEN_PACKET fresh, ref-08 + `tan.png` + BP-06 (nội thất ấm), KHÔNG attach bất kỳ bản KF03g cũ nào. 1 ảnh duy nhất, `SC13-KF03g-v13.png` 1920×1080.
- Góc máy/lớp: cận trung từ trước-trái Huyền, hơi thấp; FG rèm tối + pha lê đèn chùm mờ góc trên trái và cần/scroll violon hạ thấp mờ ở đáy khung; MG Huyền cận máy trái lớn (mặt 3/4) — Tân sâu hơn, nhỏ hơn bên phải chồm chéo từ nền vào má; BG sảnh biệt thự sâu, cửa sổ vòm sáng xế chiều + rèm + ô cửa tối xa + bokeh đèn chùm; lớp subtext/ánh sáng: light split chéo (sáng ấm bắt vai vét trắng + điểm chạm môi, mặt Huyền nửa râm lạnh), negative space ô cửa tối theo hướng mắt Huyền, eyeline khô nhìn qua máy không khép mắt.
- Producer tự soi full-size (KHÔNG tự chấm PASS): hết chu môi — môi Tân khép phẳng, mắt cụp vô tâm; Huyền cứng, mắt mở khô không đáp; áo dài nâu sẫm, vét trắng, violon hạ thấp đều có. Điểm QA độc lập cần soi kỹ: (1) điểm chạm môi nằm sát đường hàm/má dưới — xác nhận môi có thật sự ép chạm má hay chỉ kề; (2) nhẫn trên tay trái cầm cần đàn — producer thấy nhẫn có vẻ ở ngón áp út chứ chưa chắc ngón út, cần QA chốt; (3) môi Huyền hơi đỏ, tóc hơi rối/bay; (4) thân violon ở đáy khung có cảm giác nhân đôi/mờ cạnh dưới phải; (5) Tân có trẻ/đẹp hơn khóa mặt thường 32–36 hay không.
- Take `06` dòng 17 đã trỏ v13, ghi chờ QA độc lập; v1–v12 giữ trên đĩa ngoài timeline. Chưa owner duyệt, chưa commit/push.

## Review độc lập image-qa — SC13-KF03g-v13 (2026-12-29, agent riêng không producer)

> Soi lạnh `SC13-KF03g-v13.png` (1920×1080) full-size + zoom crop mặt/tay/violon, đối chiếu brief `subframes/SC13-15.md` dòng 64 (`SC13-KF03g`: hôn xã giao lạnh lên má, Huyền cứng mắt khô không đáp, 0 gợi dục; Tân vét trắng nhẫn kim cương **ngón út tay trái**; Huyền áo dài lụa nâu sẫm cũ, không trang sức, mặt ref-08 trẻ) + khóa owner vòng này (góc khác hẳn không neo v1–v12, đủ 4 lớp FG/MG/BG/subtext-ánh sáng, môi chạm má tinh tế không chu môi hài, biểu cảm nhẹ). **Không gen, không commit/push.** Internal QA không phải owner duyệt.

**Verdict vòng này: REVISE 1 FRAME — PASS 0 / Minor 0 / Major 1 / Critical 0.** `SC13-KF03g-v13.png` **Major, chưa timeline-ready**; take `06` dòng 17 giữ nguyên file v13 theo task QA này và đã ghi rõ Major tại dòng đó — chưa tự đổi sang bản cũ, chờ owner/producer chốt bản thay; `KF03h/KF03i` reframe/HOLD kế thừa KF03g cũng chưa chốt theo v13.

| Take | QA | DEF | Fix Check | Director-Intent Regression Check | Fix route |
|---|---|---|---|---|---|
| `SC13-KF03g-v13.png` | **Major** | DEF-6/7 (+DEF-1/2/8 nhẹ) | **Đạt phần đổi góc/biểu cảm, trượt 3 khóa cứng:** (1) góc khác hẳn v1–v12 thật, hết chu môi hài — môi Tân khép phẳng, biểu cảm nhẹ, không kịch/hài; đủ 4 lớp đọc được: FG rèm tối trái + pha lê đèn chùm trên trái + violon đáy khung → MG Huyền cận máy trái lớn, Tân sâu hơn phải chồm chéo vào → BG ô cửa tối sâu + cửa sổ vòm sáng/rèm phải → lớp subtext/ánh sáng light split ấm bắt vai vét trắng, mặt Huyền sáng mềm nửa râm, negative space tối sau Tân. (2) **Môi không đọc thành ép chạm má:** zoom mặt cho thấy điểm ép rõ nhất là **mũi + má/cằm Tân áp vào má–đường hàm Huyền**; môi khép nằm sát mép hàm dưới, ranh giới môi–má nhập vào bóng, không thấy môi ép/biến dạng nhẹ lên gò má — ở full-size đọc như rúc má/thì thầm, đúng kiểu lỗi từng khiến v4/v11 Major (mũi chạm thay môi), dù lần này tinh tế hơn. (3) **Nhẫn sai ngón:** zoom tay cầm cần đàn — tay phía trái cơ thể Tân, nhưng nhẫn kim cương nằm trên ngón thứ hai từ dưới trong chồng 4 ngón, dưới nó còn một ngón nữa, tức **ngón áp út tay trái, không phải ngón út**. (4) **Violon nhân đôi:** một thân/cần đàn chéo đáy khung với scroll mờ giữa khung, đồng thời tay Tân cầm một cần đàn thứ hai dựng xuống thân đàn khác ở góc dưới phải — hai violon trong một khung (DEF-6). | Subtext trượt một phần: Huyền áo dài nâu sẫm, không trang sức thấy được, mặt trẻ ref-08, người cứng, mắt mở nhìn qua máy không đáp Tân ✓; Tân vét trắng ✓. Nhưng Tân nhắm/cụp mắt rúc sát má–hàm, Huyền mắt long lanh hướng lên, môi đỏ bóng — khoảnh khắc đọc **thân mật/lãng mạn** hơn "hôn xã giao vô tâm, ghé chơi thường ngày", chạm khóa 0 gợi dục ở mức cảm xúc; mắt Huyền chưa khô lạnh hẳn, môi/makeup đỏ hơn trạng thái sa cơ không trang sức. Lệch phụ: tóc Huyền rối/bay sợi ướt trước trán, Tân trẻ/đẹp hơn khóa mặt thường 32–36. Da mịn matte, impasto ở vải/rèm/nền, không text/watermark/logo. | `REGEN_PACKET` fresh (giữ ý tưởng góc mới + 4 lớp bằng lời trong packet, **không đính v13 làm ref layout**): khóa cùng lúc môi khép phẳng **ép rõ lên gò má** (mũi không phải điểm chạm chính, không rúc hàm), nhẫn kim cương **ngón út tay trái** đọc được, **một** violon duy nhất đã hạ thấp, Huyền mắt khô không long lanh/môi nhạt, Tân vô tâm xã giao không nhắm mắt rúc tình tứ. Không `REGIONAL_INPAINT` vì lỗi nằm ở staging điểm chạm + prop nhân đôi, không phải một vùng cô lập. |

### Kết luận handoff

- `SC13-KF03g-v13.png`: **Major, chưa timeline-ready** — điện ảnh/tinh tế và đủ lớp hơn các bản trước, hết hài/chu môi, nhưng chưa đạt neo môi-chạm-má + nhẫn út + một violon. Không tự gen lại trong vòng QA này.
- Systemic: KF03g tiếp tục đổi lỗi quanh cùng 3 khóa (môi chạm má / nhẫn út trái / violon) qua v1–v13 — packet vòng sau phải kiểm cả 3 ở zoom trước khi trình QA, và tránh staging rúc má nhắm mắt vì model luôn trượt sang lãng mạn.

## Producer gen FRESH SC13-KF03g-v14 (2026-12-29, chờ QA độc lập)

- Owner: đừng neo bản cũ, gen ảnh khác với 4 lớp, môi chạm má tinh tế điện ảnh biểu cảm nhẹ. QA độc lập v13 Major: môi không ép chạm gò má (mũi chạm thay), nhẫn áp út tay trái, violon nhân đôi, hơi lãng mạn.
- Cách gen: REGEN_PACKET fresh, kiểm `ls` v14 trống trước gen; chỉ attach ref-08 + `tan.png` + BP-06 (nội thất ấm), KHÔNG attach v13 hay bất kỳ bản KF03g cũ nào. Giữ bố cục bằng lời: cận trung trước-trái Huyền hơi thấp; FG rèm/pha lê mờ; MG Huyền lớn trái, Tân sâu phải chồm chéo; BG sảnh sâu cửa vòm; light split + negative space.
- Khóa cứng trong packet: môi khép phẳng ép rõ lên gò má giữa (da má lõm nhẹ, mũi cách má không chạm), nhẫn kim cương ngón út tay trái (ngắn nhất ngoài cùng, áp út trần), MỘT violon duy nhất hạ thấp, Huyền mắt khô lạnh môi nhạt cứng không đáp áo dài nâu sẫm không trang sức, Tân vét trắng vô tâm bình thản mắt mở không rúc tình tứ mặt thường.
- Producer tự soi full-size + zoom mặt/tay (KHÔNG tự chấm PASS): chọn bản môi ép má đọc rõ nhất trong các lượt fresh của vòng này, lưu `SC13-KF03g-v14.png` 1920×1080; một violon hạ thấp duy nhất, hết nhân đôi; nhẫn nằm trên ngón ngắn nhất ngoài cùng của bàn tay đặt trên lưng ghế, ngón kề trần; Huyền áo dài nâu sẫm không trang sức, môi nhạt, không đáp; Tân vét trắng mắt mở. Điểm QA độc lập cần soi kỹ và có thể vẫn Major: (1) chóp mũi Tân ở zoom còn kề/sát má Huyền — xác nhận môi là điểm ép chính và mũi có thật sự cách má không; (2) giải phẫu bàn tay đeo nhẫn có đọc đúng tay trái không (ngón cái phía trái bàn tay úp) hay thành tay phải; (3) mắt Huyền còn hơi long lanh/hướng lên, tóc sợi rối trước trán; Tân còn trẻ/đẹp hơn khóa mặt thường 32–36.
- Take `06` dòng 17 đã trỏ v14, ghi chờ QA độc lập; v1–v13 giữ trên đĩa ngoài timeline. Chưa owner duyệt, chưa commit/push.

## Review độc lập image-qa — SC13-KF03g-v14 (2026-12-29, agent riêng không producer)

> Soi lạnh `SC13-KF03g-v14.png` (1920×1080) full-size + zoom crop mặt/tay-violon, đối chiếu brief `subframes/SC13-15.md` dòng 64 (`SC13-KF03g`: hôn xã giao lạnh lên má, Huyền cứng mắt khô không đáp, 0 gợi dục; Tân vét trắng nhẫn kim cương **ngón út tay trái**; Huyền áo dài lụa nâu sẫm cũ, không trang sức) + khóa owner vòng này (góc khác hẳn không neo v1–v12, đủ 4 lớp FG/MG/BG/subtext-ánh sáng, môi ép chạm gò má tinh tế không chu môi hài, 1 violon, Huyền cứng mắt khô không đáp áo nâu sẫm không trang sức, Tân vét trắng vô tâm). **Không gen, không commit/push.** Internal QA không phải owner duyệt.

**Verdict vòng này: ACCEPT_MINOR — PASS 0 / Minor 1 / Major 0 / Critical 0.** `SC13-KF03g-v14.png` **Minor, đủ điều kiện owner visual lock** (thay các bản v1–v13 ngoài timeline); take `06` dòng 17 đã ghi verdict Minor tại dòng đó. `KF03h/KF03i` reframe/HOLD kế thừa KF03g chốt theo v14 nếu owner duyệt.

| Take | QA | DEF | Fix Check | Director-Intent Regression Check | Fix route |
|---|---|---|---|---|---|
| `SC13-KF03g-v14.png` | **Minor** | DEF-1/7/8 nhẹ | **Đạt cả 3 khóa cứng từng khiến v13 Major:** (1) **môi ép chạm má đọc rõ** — zoom mặt: môi Tân khép phẳng ép trực tiếp lên má dưới/gò má Huyền, đường môi và điểm ép thấy rõ ở full-size, không chu môi hài/diễn, không rúc tóc/thái dương (chóp mũi cũng kề chạm má phía trên môi, nhưng môi là điểm ép chính, không còn kiểu mũi-chạm-thay-môi của v4/v11/v13); (2) **nhẫn đúng ngón út tay trái** — zoom tay úp trên lưng ghế: ngón cái phía trái, nhẫn kim cương trên ngón ngắn nhất ngoài cùng phía phải, ngón áp út kề trần, đủ 5 ngón, giải phẫu đọc đúng tay trái; (3) **một violon duy nhất** hạ thấp đáy khung, hết nhân đôi v13. Góc khác hẳn v1–v12 (cận trung trước-trái Huyền, không POV cạnh bàn cũ), đủ 4 lớp: FG rèm tối chéo + pha lê đèn chùm mờ → MG Huyền lớn trái, Tân sâu phải chồm chéo → BG cửa vòm sáng trái + sảnh sâu/ô cửa tối/đèn chùm phải → lớp subtext light split ấm bắt vai vét trắng + điểm chạm môi, negative space tối sau Tân. | Subtext giữ: Huyền cứng thẳng, không đáp, không khép mắt hưởng ứng, áo dài nâu sẫm, không trang sức thấy được, môi nhạt; Tân vét trắng, mắt mở, biểu cảm phẳng vô tâm xã giao, **0 gợi dục** ở mức hành động. **Lệch phụ không chặn:** mắt Huyền còn hơi long lanh/hướng lên mơ màng hơn "khô lạnh hướng chéo khoảng trống" (chưa thành đáp ứng/lãng mạn rõ); tóc sợi rối/ướt trước trán (systemic đã ghi); Tân trẻ/đẹp hơn khóa mặt thường 32–36, bàn tay đeo nhẫn gân/già hơn mặt và cụm kim cương hơi to; violon còn cầm hạ thấp thay vì đã đặt xuống bàn như brief dòng 64 (đúng khóa owner vòng này "1 violon hạ thấp"); mặt Huyền sáng mềm đều hơn light split nửa râm lạnh brief. Da mịn matte, impasto ở vải/rèm/nền, không text/watermark/logo. | `ACCEPT_MINOR` — owner visual lock; owner quyết giữ v14 hay gen lại chỉ vì mắt long lanh/tóc rối (không khuyến nghị gen lại: 3 khóa cứng môi/nhẫn/violon đã khép cùng lúc sau 13 vòng đổi lỗi) |

### Kết luận handoff

- `SC13-KF03g-v14.png`: **Minor, eligible for Owner visual lock** — môi ép má tinh tế không hài + nhẫn út tay trái + 1 violon + 4 lớp + góc mới đều đạt; lệch phụ chỉ ở mắt hơi long lanh, tóc rối, Tân trẻ/tay gân.
- Systemic: chuỗi đổi lỗi KF03g v1–v13 (môi chạm má / nhẫn út trái / violon) đã khép ở v14 khi packet khóa cả 3 + staging góc mới; giữ packet kiểm zoom 3 điểm này cho khung cận tương tự.

## Owner chọn bản đầu — SC13-KF03g-v5 (2026-12-29)

- Owner xem `SC13-KF03g-v14.png` và chốt: “tệ, thui lấy ảnh đầu nhé” — take `06` dòng 17 trả về **`SC13-KF03g-v5.png`** (bản đầu trình owner, QA độc lập Minor ở mục v5 trên).
- `SC13-KF03g-v14.png` và v6–v13 giữ trên đĩa **ngoài timeline**, không xóa file. `KF03h/KF03i` reframe/HOLD kế thừa theo v5.
- Chưa commit/push.
