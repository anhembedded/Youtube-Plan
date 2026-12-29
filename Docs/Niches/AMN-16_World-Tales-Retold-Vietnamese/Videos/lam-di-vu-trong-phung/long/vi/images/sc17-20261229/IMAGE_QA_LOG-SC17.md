# IMAGE_QA_LOG — SC-17 Công bố (2026-12-29, chờ owner duyệt)

> QA section độc lập (không phải producer, không gen/sửa take). Đối chiếu `subframes/SC16-20.md` §SC-17 (đồng bộ `06_COMIC_PAGE_DIRECTION.md`), skill `youtube_plan_image_qa`, `assets/anchors/README.md`, mặt Huyền `ref-08-huyen-age20-challenging.png` (identity-only, tuổi đích ~22–24). Soi full-size từng file trên đĩa. Minor giữ, Major liệt kê gen lại. Internal QA không phải owner duyệt.

## Tổng hợp

- Nhịp gen: **10** (4 MASTER_KF 2048×1152: KF01a/02a/03a/04a + 6 NEW_IMG/EDIT_FROM_KF 1920×1080). Đúng danh sách file trên đĩa, không thừa/thiếu.
- Kết quả sau chấm lại v2 (2026-12-29): **PASS 2 / Minor 8 / Major 0 / Critical 0** — `SC17-KF03a-v2` **Minor** thay v1 Major, đủ điều kiện vào timeline, chờ owner duyệt.
- Huyền dứt khoát không van xin đạt ở KF01d/KF03b (ngồi thẳng, mắt khô dò hỏi, tay đan lòng); mặt oval dài hàm thon đúng họ ref-08, tuổi ~22–24, stud + cổ đứng lụa đỏ sẫm nhất quán, 0 chữ trên vở. Quý chuyển lạnh ở KF04a đọc được qua ánh xanh cắt mặt.
- Anti-stage phần lớn đạt (vai/tóc Huyền FG OTS, vở FG, phòng sâu BG ở KF02c), không hàng ngang/dollhouse/sáng phẳng toàn khung. KF03a v1 copy bố cục KF02g (Major cũ) đã thay bằng v2 khác góc.

## Major cũ — đã gen lại, chấm lại v2: Minor (ACCEPT_MINOR, chờ owner duyệt)

1. **`SC17-KF03a` v1** — DEF-7/DEF-3 Major (lỗi cũ): gần **trùng bố cục/góc của KF02g** (cùng cận 3/4 Huyền phải khung, vở FG dưới trái, đèn dầu BG trái, tóc xõa bay cùng hướng) nên hai nhịp hiểu-ra → buông-phòng-thủ thành một khung lặp; thêm bàn tay FG trái vươn về máy **ngón dính thành khối mờ**, không đọc "tay vừa rời gáy vở" theo brief, môi hé + đuôi kẻ mắt làm nét thanh thản thành hơi mời gọi. KEEP: mặt Huyền đẹp dịu mắt khô thẳng, stud/cổ đứng, đèn ấm, vở thấp đáy khung. CHANGE: góc **khác hẳn KF02g** (vd thấp ngang bàn từ phía vở nhìn lên vai Huyền thả lỏng, hoặc trung cảnh lệch trái với khoảng tối rộng), tay **rời hẳn gáy vở hạ xuống rõ ngón** trong MG không chĩa máy, môi khép mềm, giảm kẻ mắt.

   **Chấm lại `SC17-KF03a-v2.png` (full-size, so `SC17-KF02g`): Minor.** Fix Check: góc khác hẳn KF02g — trung cảnh Huyền lệch phải nhìn xuống trái về vở trên bàn, chai mờ FG trái, đèn dầu BG phải (KF02g cận mặt ngước phải, vở FG lớn đáy khung); tay đặt trên bàn cạnh vở rõ ngón, không chĩa máy; môi khép mềm, kẻ mắt nhẹ, tóc xõa yên trên vai không bay, stud vàng + cổ đứng lụa đỏ sẫm, mắt khô, da matte clean oil, 0 chữ. Director-Intent: buông phòng thủ đọc được qua vai thả, nét dịu. Minor còn lại DEF-7: eyeline hạ xuống vở thay vì thẳng sang Tôi theo brief, tay đã đặt yên cạnh vở nên khoảnh khắc "vừa rời gáy vở" chưa thật rõ. Không chặn timeline — `ACCEPT_MINOR`, owner quyết mắt cuối.

## Systemic (không chặn riêng từng khung, producer lưu ý khi gen lại)

- **Tóc Huyền bay như có gió trong phòng kín** KF01a/KF02a/KF02g/KF03a: nhất quán trong lô nhưng sai vật lý đêm lặng; regen tránh tóc bay ngang.
- **Người dẫn bảnh + hơi cười** KF01a/KF02a: chưa lấn Huyền như SC16-KF03a vì Huyền giữ FG, nhưng vẫn trái khóa plain; KF02a còn bàn tay Quý trơ ở rìa phải tối (người không đọc rõ).
- **Pose cằm ngước** KF02g: brief cúi xuống vở rồi sắp ngước, hình đã ngước hẳn nhìn xa — "thách thức" là nét mặt không phải thái độ. Minor vì eyeline sang Tôi vẫn đúng subtext hiểu ra.
- Vở tiếp tục đọc sách da dày (KF02e), bút máy trên bàn KF01a/KF02e hơi hiện đại so với vở viết tay — Minor đạo cụ.

## Bảng take

| Nhịp | Mode | Take | QA | Ghi chú |
|---|---|---|---|---|
| `SC17-KF01a` | MASTER_KF | `SC17-KF01a.png` | Minor | DEF-6/1 Minor: tóc Huyền bay trong phòng, Tôi bảnh, bút máy trên bàn; OTS Huyền FG → Tôi cầm vở MG → Quý rìa bóng BG đủ 3 lớp |
| `SC17-KF01b` | NEW_IMG | `SC17-KF01b.png` | Minor | DEF-3 Minor: tay Huyền 4 ngón rõ ngón cái khuất, tay Tôi nắm vở ngón dính nhẹ, đèn FG cháy sáng lớn; khoảng hở tay–vở kể ngập ngừng đạt |
| `SC17-KF01d` | EDIT_FROM_KF | `SC17-KF01d.png` | Minor | DEF-4 Minor: vệt sáng xanh sau lưng hơi như sáng ngày, môi đỏ hơn son nhạt khóa; ngồi thẳng mắt khô dò hỏi không van xin, vở FG mờ đạt |
| `SC17-KF02a` | MASTER_KF | `SC17-KF02a.png` | Minor | DEF-1/7 Minor: Tôi bảnh hơi cười nghiêng đầu, tóc Huyền bay, tay Quý trơ rìa phải; OTS + đèn ấm + vở khép yên đạt điềm tĩnh |
| `SC17-KF02c` | NEW_IMG | `SC17-KF02c.png` | PASS | Đối xứng lệch Huyền sáng trái, phòng tối sâu + giường BG phải, chai FG; mắt khô chùng nhẹ đúng "con nhà tử tế" |
| `SC17-KF02e` | EDIT_FROM_KF | `SC17-KF02e.png` | PASS | Vở khép yên giữa bàn trong sáng đèn hẹp, hai bóng mờ hai phía, 0 chữ; tiết chế trang nghiêm đạt |
| `SC17-KF02g` | NEW_IMG | `SC17-KF02g.png` | Minor | DEF-7/1 Minor: cằm ngước nhìn xa thay vì cúi vở sắp ngước, đuôi kẻ mắt rõ; mắt khô dịu thẳng thôi phòng thủ vẫn đạt |
| `SC17-KF03a` | MASTER_KF | `SC17-KF03a-v2.png` | Minor | DEF-7 Minor: v2 thay v1 Major — góc khác hẳn KF02g, tay rõ ngón đặt bàn cạnh vở không chĩa máy, môi khép, kẻ mắt nhẹ, tóc yên; eyeline hạ xuống vở thay vì thẳng sang Tôi (mục Major cũ) |
| `SC17-KF03b` | EDIT_FROM_KF | `SC17-KF03b.png` | Minor | DEF-7 Minor: tường BG phẳng sáng đều, lớp sâu mỏng; tay đan lòng rõ ngón, ngồi thẳng bình thản, vở FG trái đạt trao quyền |
| `SC17-KF04a` | MASTER_KF | `SC17-KF04a.png` | Minor | DEF-4/7 Minor: vệt sáng trắng lạnh cắt mặt hơi cứng, Quý cúi buồn hơn nheo xét nét; plain, lạnh dần rõ, vở/vai FG mờ đạt chuyển sắc |

## Kết luận

**ĐẠT VÀO TIMELINE (chờ owner duyệt):** `SC17-KF03a-v2` Minor thay v1 Major; cả cảnh PASS 2 + Minor 8 + Major 0. Take đã ghi vào `06_COMIC_PAGE_DIRECTION.md` mục `Take SC-17`. Internal QA không phải owner duyệt. Không commit/push.

## Vòng gu mới 2026-12-29 — QA độc lập chấm 7 khung gen lại (owner duyệt gu mẫu +3 phóng khoáng đời)

> Owner duyệt gu mẫu Huyền SC16–18: mặt già hơn +3 (đọc ~22–24, vẫn đẹp, ref-08 long oval/tapered jaw, nét yếu đuối-thách thức là nét mặt), cử chỉ phóng khoáng đời thả lỏng, biểu cảm tinh tế. Mẫu: `SC17-KF03a-sample-older-v2.png`, `images/sc16-20261229/SC16-KF01a-sample-older.png`. QA độc lập (không gen) soi full-size từng khung + zoom crop tay (`KF01b-v2/KF02c-v2/KF03a-v3` đếm ngón), đối chiếu `subframes/SC16-20.md` §SC-17 + ref-08. PASS/Minor vào take `06`; Major giữ take cũ, producer gen lại (`REGEN_PACKET`, không đính ảnh lỗi làm ref). Internal QA không phải owner duyệt từng khung. Không commit/push, không xóa file. Giữ nguyên không chấm lại: `KF02a/KF02e/KF04a`.

**Kết quả vòng này: PASS 1 / Minor 3 / Major 3 / Critical 0** → 4 khung vào take, 3 khung Major gen lại.

| Khung mới | QA | Fix Check (gu +3 / phóng khoáng / tinh tế) | Director-Intent Regression + lỗi cụ thể | Take / fix route |
|---|---|---|---|---|
| `SC17-KF01a-v2.png` | **Major** DEF-7 | Huyền profile FG trái thả lỏng, stud + cổ đứng đúng, nhưng mặt profile không đọc được tuổi +3; Tôi/Quý plain không lấn | Brief: Tôi **cầm vở sang chỗ mình nằm**, Huyền dõi theo, Quý rìa bóng. Hình: Tôi đã ngồi trên giường **cầm vở mở đọc** — đọc trước beat, mất hành động đổi tay sở hữu. Lớp FG Huyền/bàn đèn MG/Quý BG thì đạt | **Không thay take**, giữ `SC17-KF01a.png`. `REGEN_PACKET`: Tôi đang bước/nghiêng người cầm vở khép sang phía nằm, chưa mở đọc; Huyền 3/4 đủ đọc 22–24 dõi theo |
| `SC17-KF01b-v2.png` | **Major** DEF-3 | Cử chỉ tay vươn ngập ngừng + khoảng hở tay–vở đúng brief, tay áo đỏ sẫm, đèn/chén FG đủ lớp | Zoom macro tay focal: chỉ **4 ngón, thiếu ngón cái** ở phía máy (tay úp vươn, ngón cái phải lộ phía gần) — lỗi anatomy ngay chủ thể khung, không phải occlusion thuyết phục. Tay Tôi giữ vở + 0 chữ đạt | **Không thay take**, giữ `SC17-KF01b.png`. `REGEN_PACKET` macro tay: đủ 5 ngón đọc được, ngón cái phía máy, giữ khoảng hở ngập ngừng |
| `SC17-KF01d-v2.png` | **PASS** | Mặt đọc ~22–23 long oval đúng ref-08, ngồi thẳng nhưng tay đặt bàn thả lỏng đời, mắt khô dò hỏi tinh tế không van xin/kịch | Vở FG trái trên tay Tôi mờ, Huyền MG, đèn/tường BG đủ lớp, stud + cổ đứng lụa đỏ sẫm, 0 chữ | **Vào take** |
| `SC17-KF02c-v2.png` | Minor DEF-3/7 | Huyền sáng trái đọc ~22, tay buông thõng trên tay ghế phóng khoáng, mắt chùng nhẹ đúng "con nhà tử tế", stud + cổ đứng đúng | Đối xứng lệch + phòng tối sâu phải + chai bia FG đúng brief. Minor: zoom tay thõng chỉ đọc rõ 2–3 ngón, còn lại nhập bóng (khung nhỏ/tối nên không chặn); 2/3 phải rất tối, mặt hơi nhỏ | **Vào take** `ACCEPT_MINOR` |
| `SC17-KF02g-v2.png` | Minor DEF-1/7 | Tỳ tay lên bàn thả lỏng kiểu mẫu, mặt đọc ~22–23, mắt khô dịu thôi phòng thủ, tay phẳng đủ ngón | Vở FG mờ, đèn BG, stud + cổ đứng đúng, 0 chữ. Minor: cằm hơi ngước nhìn lên Tôi thay vì cúi vở sắp ngước, môi đỏ hơn son nhạt khóa | **Vào take** `ACCEPT_MINOR` |
| `SC17-KF03a-v3.png` | Minor DEF-6/7 | Gần mẫu duyệt `sample-older-v2`: tựa bàn phóng khoáng, mặt đọc ~23 đẹp dịu mắt khô thẳng, stud vàng + cổ đứng đúng; zoom tay trên vở đếm đủ 5 đầu ngón (ngón cái khuất một phần sau mép vở) | Đèn/cửa sổ BG + bàn/vở FG đủ lớp, không khóc/cười lớn. Minor: tay vẫn đặt trên vở chưa đọc "vừa rời gáy vở", thêm mép vở thứ hai góc dưới trái, bố cục rất gần `KF02g-v2` (cùng tựa bàn nhìn phải) — hai nhịp hiểu-ra → buông phòng thủ hơi rhyme | **Vào take** `ACCEPT_MINOR`, owner quyết mắt cuối về độ rhyme với `KF02g-v2` |
| `SC17-KF03b-v2.png` | **Major** DEF-7 | Mặt đọc ~22–23, stud + cổ đứng đúng, tay đan lòng đủ ngón, biểu cảm điềm tĩnh tinh tế | Trượt khóa gu mới: **ngồi thẳng cứng tay đan lòng, lưng ghế thẳng, tường phẳng BG** = pose catalog/stage, kém thả lỏng phóng khoáng đời (producer tự ghi lệch này). Lớp sâu mỏng, vở FG trái + đèn BG chỉ cứu một phần. Brief cũ "ngồi thẳng" không còn là chuẩn sau gu mẫu owner duyệt | **Không thay take**, giữ `SC17-KF03b.png`. `REGEN_PACKET`: tựa lệch một bên/tỳ khuỷu bàn hoặc vai thả xiên, tay buông lỏng không đan chặt, FG vở/bàn che khuất + BG sâu, giữ eyeline thẳng dứt khoát |

**Systemic vòng này:** khung tựa bàn đạt gu mẫu tốt nhất (`KF02g-v2/KF03a-v3`); pose ngồi thẳng đan tay (`KF03b-v2`) và macro tay thiếu ngón (`KF01b-v2`) là hai lỗi lặp cần khóa cứng trong packet regen.

## Vòng gen lại tiếp 2026-12-29 — QA độc lập chấm 3 khung (gu Huyền +3 phóng khoáng đời)

> QA độc lập (không gen), soi full-size + zoom crop mặt/tay đếm ngón từng khung, đối chiếu `subframes/SC16-20.md` §SC-17, mẫu duyệt `SC17-KF03a-sample-older-v2.png` + `images/sc16-20261229/SC16-KF01a-sample-older.png`, ref-08 (identity-only, đích đọc ~22–24). PASS/Minor vào take `06`; Major giữ take cũ, producer gen lại (`REGEN_PACKET`, không đính ảnh lỗi làm ref). Internal QA không phải owner duyệt từng khung. Không commit/push, không xóa file.

**Kết quả vòng này: PASS 0 / Minor 2 / Major 1 / Critical 0** → 2 khung vào take, 1 khung Major gen lại.

| Khung mới | QA | Fix Check (gu +3 / phóng khoáng / tinh tế) | Director-Intent Regression + lỗi cụ thể | Take / fix route |
|---|---|---|---|---|
| `SC17-KF01a-v3.png` | Minor DEF-1/7 | Hết lỗi v2 đọc mở: Tôi đang bước cầm vở khép sang phía giường nằm, Huyền profile FG trái dõi theo mắt khô tinh tế, stud + cổ đứng đúng; zoom tay Tôi giữ vở 4 ngón trên bìa + ngón cái sau bìa hợp lý | Đèn/chén FG, Tôi MG, giường + Quý rìa bóng BG phải, lệch trục Z, 0 chữ. Minor: Huyền thuần profile nên tuổi +3 đọc ~22 kém rõ hơn mẫu 3/4, Tôi đứng cao giữa khung khá bảnh nhưng không lấn scale Huyền FG | **Vào take** thay `SC17-KF01a.png`, `ACCEPT_MINOR` |
| `SC17-KF01b-v3.png` | **Major** DEF-3 | Cử chỉ tay vươn chạm mép vở ngập ngừng + đèn/chén FG mờ + 0 chữ đạt; nhưng fix tay **chưa đạt**: zoom macro focal đếm 4 ngón dài đúng thứ tự tay phải úp (trỏ dài nhất phía bắc → út ngắn phía nam) mà **thiếu ngón cái ở phía bắc ngón trỏ**, chỉ có một đầu ngón lạ ló dưới ngón trỏ/giữa — sai phía anatomy, không phải occlusion thuyết phục | Thêm: đầu ngón đã chạm bìa vở nên khoảng hở ngập ngừng của brief gần như mất, tay Tôi giữ vở chỉ còn cổ tay sau vở. Lỗi lặp đúng lỗi v2 ở chủ thể macro | **Không thay take**, giữ `SC17-KF01b.png`. `REGEN_PACKET` macro tay: tay phải úp đủ 5 ngón đọc được, ngón cái rõ phía máy/bắc ngón trỏ, giữ khoảng hở nhỏ tay–bìa vở |
| `SC17-KF03b-v3.png` | Minor DEF-3/7 | Hết lỗi v2 ngồi thẳng cứng: tựa lệch bàn/gối phóng khoáng kiểu mẫu, tay buông thõng thả lỏng (zoom 4 ngón thõng, ngón cái khuất sau gối), mặt 3/4 đọc ~22–23 long oval đúng ref-08, mắt khô thẳng dứt khoát tinh tế, stud + cổ đứng đúng | Vở FG trái, đèn FG phải, cửa sổ BG đủ lớp, 0 chữ, không đan tay stage. Minor: bố cục rhyme khá gần `KF03a-v3`/mẫu duyệt (cùng tựa bàn nhìn phải), môi đỏ hơn son nhạt khóa | **Vào take** thay `SC17-KF03b.png`, `ACCEPT_MINOR`, owner quyết mắt cuối về độ rhyme với `KF03a-v3` |

**Systemic vòng này:** pose tựa/thả đạt gu mẫu (`KF03b-v3`); macro tay focal (`KF01b`) vẫn là lỗi lặp 2 vòng — packet regen phải khóa ngón cái đúng phía + khoảng hở tay–vở, QA zoom đếm ngón trước khi trình.

## Vòng gen lại tiếp 2026-12-29 — QA độc lập chấm `SC17-KF01b-v4.png` (macro tay)

> QA độc lập (không phải producer, không gen/sửa take), soi full-size 2048×1152 + zoom crop tay Huyền / khoảng tay–vở / tay Tôi giữ vở đếm ngón, đối chiếu `subframes/SC16-20.md` §SC-17 `SC17-KF01b` (CU profile-drift, tay Huyền vươn hụt, khoảng hở đầu ngón–bìa vở nhấn chần chừ, 0 chữ, tay áo lụa đỏ sẫm, đêm đèn dầu). PASS/Minor vào take `06`; Major giữ take cũ. Internal QA không phải owner duyệt. Không commit/push, không xóa file.

**Kết quả: Minor DEF-3/7 — `ACCEPT_MINOR`, vào take thay `SC17-KF01b.png`, chờ owner duyệt.**

| Khung mới | QA | Fix Check | Director-Intent Regression + lỗi cụ thể | Take / fix route |
|---|---|---|---|---|
| `SC17-KF01b-v4.png` | Minor DEF-3/7 | Hết lỗi lặp v2/v3: zoom macro đếm **đủ 5 ngón** tay Huyền — 4 ngón dài tách rõ (trỏ vươn xa nhất → út ngắn nhất phía nam, móng ngắn tự nhiên, khớp đọc được) + **ngón cái ló rõ đầu/móng phía bắc sau ngón trỏ**, ngăn cách bằng khe tối, occlusion thuyết phục. **Khoảng hở tay–vở rõ và lớn**: đầu ngón dừng giữa khung, góc vở ở phải khung, dải bàn tối ở giữa — không chạm bìa như v3, cử chỉ vươn hụt/ngập ngừng đọc ngay | Đúng brief: CU ngang mặt bàn, chén sứ mờ FG trái dưới, tay Huyền tay áo lụa đỏ sẫm MG sáng đèn ấm, ngực/tay áo vét sẫm của Tôi + vở sờn 0 chữ BG phải đang rời khung, không lộ mặt (withhold), nền nâu tối, eye path tay → khoảng hở → vở. Minor còn lại: ngón cái chỉ lộ đầu ngón nên phải zoom mới đếm chắc; ngón trỏ vươn xa hơn ngón giữa (thứ tự dài hơi lệch, đọc như với tay nên không chặn); tay Tôi giữ vở chỉ rõ ngón cái trên bìa, các ngón dưới mép vở nhập thành khối mờ (bị vở che, vai phụ); đèn dầu thành quầng sáng BG sau vở thay vì mép đèn FG như brief (chén sứ FG bù lớp sâu); khớp tay Huyền hơi gồ/bóng dầu, vở hơi dày kiểu sách da | **Vào take** thay `SC17-KF01b.png`, `ACCEPT_MINOR`, owner quyết mắt cuối |

## Vòng khóa ren đỏ cổ V 2026-12-29 — QA độc lập chấm take hiện hành SC-17

> QA section độc lập (không phải producer, không gen/sửa take). Đối chiếu khóa owner 2026-12-29 trong `06_COMIC_PAGE_DIRECTION.md` + `subframes/SC16-20.md`: Huyền SC01+SC16+SC17 áo dài ren ĐỎ cổ V nhỏ hở ngực nhẹ tinh tế (không rẻ/phô), mặt ~24–26 (ref-08 +3 tuổi, vẫn đẹp), cử chỉ phóng khoáng đời, biểu cảm nhẹ không hài/kịch, anti-stage 4 lớp, clean oil da mịn, má/mày/mắt tự nhiên, tay đúng ngón, tỉ lệ, Huyền không cao vượt. Soi từng file 2048×1152 + contact sheet + zoom crop tay cận/cổ áo nghi vấn. Minor giữ (`ACCEPT_MINOR`), Major/Critical liệt kê hướng gen lại. Internal QA không phải owner duyệt. Không commit/push.

**Kết quả SC-17 (8 khung): PASS 2 / Minor 4 / Major 2 / Critical 0.**

| File | QA | Nhận xét / lỗi cụ thể | Fix route |
|---|---|---|---|
| `SC17-KF01a-v4.png` | Minor DEF-3/2 | Profile Huyền FG, cổ V sâu phía bên, Tôi cầm vở MG, giường/Quý BG đủ lớp, mặt ~24; Tôi cao/dài tỉ lệ | `ACCEPT_MINOR` |
| `SC17-KF01b-v5.png` | **Major DEF-3** | Zoom macro tay focal: chỉ **4 ngón duỗi đọc được, không thấy ngón cái** (không occlusion thuyết phục ở chủ thể macro — lỗi lặp đúng các vòng v2/v3, v4 từng đạt); tay Tôi ngón dưới vở dính thành khối, vở dày | `REGEN_PACKET` macro: tay Huyền đủ 5 ngón đọc được, ngón cái rõ đúng phía, giữ khoảng hở tay–vở, ren đỏ tay áo; QA zoom đếm ngón trước khi trình |
| `SC17-KF01d-v3.png` | **PASS** | Cổ V nhỏ rõ, tựa ghế phóng khoáng, mặt ~24, vở FG → Huyền → cửa/tối BG | Vào timeline chờ owner |
| `SC17-KF02a-v2.png` | **Major DEF-6/1** | **Tay ma của người thứ ba ló ở rìa phải giữa khung** (chỉ tay, không thân/mặt) — đạo cụ/người thừa focal-edge; thêm Tôi trẻ bảnh hiện đại, cổ sau Huyền đọc cổ đứng | `REGEN_PACKET` hoặc inpaint xóa tay rìa phải + khóa Tôi plain; giữ OTS lưng ren đỏ |
| `SC17-KF02c-v3.png` | **PASS** | Cổ V rõ tinh tế, tay buông thõng phóng khoáng đời, chai FG → Huyền → đèn/bed BG, mặt ~24–25 | Vào timeline chờ owner |
| `SC17-KF02g-v3.png` | Minor DEF-2 | Mặt ~24 đẹp, tựa bàn phóng khoáng, tay đủ ngón dài; cổ V bị tóc che, chỉ đọc khe nhỏ | `ACCEPT_MINOR` |
| `SC17-KF03a-v4.png` | Minor DEF-2/3 | Mặt ~24, tay trên vở ngón dài hợp lý, cửa sổ/đèn BG; V một phần bị tóc che | `ACCEPT_MINOR` |
| `SC17-KF03b-v4.png` | Minor DEF-1/7 | Cổ V nhỏ rõ; mặt trẻ ~22–23, ngồi thẳng tay xếp trong lòng hơi cứng/thiếu phóng khoáng, stage nhẹ dù có bàn/vở FG | `ACCEPT_MINOR` |

**Systemic SC-17:** macro tay KF01b thiếu ngón cái là lỗi lặp nhiều vòng — packet phải khóa anatomy tay; còn lại cổ V/ren đỏ đạt, tuổi mặt đạt ở KF01d/KF02c.

## Vòng gen lại sửa Major 2026-12-29 (tối) — QA độc lập chấm 2 file SC-17

> QA section độc lập (không phải producer, không gen/sửa take/commit). Soi full-size 2048×1152 + zoom crop macro tay `KF01b` đếm ngón và tay Tôi `KF02a`, đối chiếu khóa owner 2026-12-29 trong `06` (Huyền ren đỏ cổ V nhỏ hở nhẹ tinh tế, mặt ~24–26 già hơn ~3, phóng khoáng đời, biểu cảm nhẹ, anti-stage 4 lớp) + brief `subframes/SC16-20.md` §SC-17. Internal QA không phải owner duyệt.

**Kết quả SC-17 vòng này: PASS 0 / Minor 2 / Major 0 / Critical 0.**

| File | QA | Fix Check | Director-Intent Regression + lỗi cụ thể | Fix route |
|---|---|---|---|---|
| `SC17-KF01b-v6.png` | Minor DEF-3/6 | Hết lỗi lặp thiếu ngón cái: zoom macro đếm **đủ 5 ngón một tay** — ngón cái rõ phía dưới kèm móng, trỏ vươn xa nhất, giữa/áp út/út tách rõ thứ tự; **khoảng hở tay–vở rõ**, đầu ngón không chạm bìa, cử chỉ vươn hụt ngập ngừng đọc ngay; tay áo ren đỏ xuyên nhẹ | FG đèn dầu mờ trái + chén sứ mờ dưới → MG tay Huyền sáng ấm → BG áo vét sẫm Tôi + vở sờn 0 chữ phải; không lộ mặt đúng withhold. Minor: ngón trỏ dài hơn ngón giữa (đọc như đang với), móng tay hơi bóng/kiểu manicure, vở dày kiểu sách da | `ACCEPT_MINOR`, chờ owner duyệt |
| `SC17-KF02a-v3.png` | Minor DEF-3/7 | Hết tay ma rìa phải v2 (soi kỹ rìa phải: không tay/người thứ ba); Tôi plain mặt thường, vét sẫm cà vạt lỏng, không bảnh hiện đại; Huyền ren đỏ cổ V nhỏ rõ, tóc xõa, stud nhỏ | FG đèn dầu+chén trái → MG Huyền trái/bàn chéo/Tôi phải tay trên vở → BG cửa tối teal giữa + rèm/đèn đỏ; mặt Huyền ~24 biểu cảm nhẹ mắt hướng Tôi. Minor: hai người ngồi hai phía bàn hơi đối xứng two-shot (bàn chéo + cửa sâu cứu lớp), tay Tôi zoom ngón đủ nhưng da gân guốc già hơn mặt, tay Huyền trong lòng ngón dài dính nhẹ, cổ V sâu hơn "nhỏ" một chút vẫn tinh tế | `ACCEPT_MINOR`, chờ owner duyệt |

**Systemic vòng này:** macro tay KF01b đã đạt sau nhiều vòng thiếu ngón cái; không còn Major SC-17 trong 2 file chấm lại.

## Vòng v7 2026-12-29 (tối) — QA độc lập chấm `SC17-KF01b-v7.png` (macro tay, sau owner bắt lỗi v6)

> QA section ĐỘC LẬP (không phải producer, không gen/sửa ảnh). Soi full-size 2048×1152 + ZOOM CROP tay Huyền (crop giữa khung + crop chặt cổ tay–đầu ngón, phóng 2×) đếm ngón từng ngón, crop tay Tôi/vở; đối chiếu brief `subframes/SC16-20.md` `SC17-KF01b`, owner lock take SC-17 trong `06_COMIC_PAGE_DIRECTION.md` (ren đỏ cổ V nhỏ, ~24–26, phóng khoáng đời), lỗi owner bắt ở v6 (ngón trỏ tách rời/dài, 3 ngón cuộn như tay thứ hai, lòng bàn tay hõm vặn, vở dày trôi). Macro tay là chủ thể focal: anatomy sai = Major, không nương tay vì producer nói đã zoom. Internal QA không phải owner duyệt. Không commit/push, không xóa file.

**Kết quả: Minor DEF-8/2/7 — `ACCEPT_MINOR`, giữ take `06` = `SC17-KF01b-v7.png`, chờ owner duyệt. PASS 0 / Minor 1 / Major 0 / Critical 0 (1 khung chấm vòng này).**

| Khung | QA | Fix Check (lỗi v6 owner bắt) | Director-Intent Regression + lỗi cụ thể còn lại | Take / fix route |
|---|---|---|---|---|
| `SC17-KF01b-v7.png` | Minor DEF-8/2/7 | **Hết cả 4 lỗi v6.** Zoom đếm ngón tay Huyền đủ **5/5 một tay, một mặt phẳng mu bàn tay**: (1) ngón **cái** phía dưới-trước, gốc nối gò cái/mu tay, móng rõ, tách khỏi trỏ bằng khe tối; (2) ngón **trỏ** gốc khớp nối mu tay, duỗi về phía vở, không tách rời/không dài bất thường so ngón giữa; (3) ngón **giữa** song song sát trỏ, đầu ngón sau trỏ một nhịp; (4) ngón **áp út** ló đầu/móng sau ngón giữa; (5) ngón **út** đầu ngắn nhất ló phía sau áp út. Không ngón thừa/thiếu/dính thành khối/chồng sai phía; gốc áp út/út nhập bóng mu tay do các ngón khép sát cùng mặt phẳng — occlusion thuyết phục, không đọc tay thứ hai. Không còn 3 ngón cuộn, không lòng bàn tay hõm vặn (thấy mu tay úp thả lỏng). Cổ tay nối thẳng tay áo ren đỏ, không gãy trục. **Khoảng hở tay–vở rõ**: đầu trỏ/giữa dừng trước góc vở, dải bàn tối ở giữa, không chạm. **Vở mỏng** kiểu tập giấy/vở sờn, bìa trơn **0 chữ**, góc trái chạm mặt bàn + bóng tiếp xúc, không trôi; **tay Tôi giữ vở rõ**: ngón cái đè mặt trên bìa, ngón dưới đỡ mép trước, cổ tay áo vét sẫm + măng-sét sáng rìa phải | Đúng brief/withhold: không lộ mặt, cử chỉ tay vươn hụt ngập ngừng nhưng thả lỏng phóng khoáng đời (tay nghỉ/vươn nhẹ trên bàn, không chộp), eye path đèn/chén FG trái mờ → tay Huyền MG → khoảng hở → vở/tay Tôi phải; anti-stage đạt (hai cánh tay chéo từ hai rìa, lệch trục, không hàng ngang/catalog). Lớp: FG đèn dầu + chén sứ mờ trái/dưới, MG tay Huyền + mặt bàn + vở/tay Tôi, BG thân áo ren đỏ + tóc trái / ngực vét sẫm Tôi phải, far vách/rèm tối giữa khung. Minor còn lại: (a) DEF-8 da mu tay/ngón cái hơi impasto + nếp khớp/gân đọc tay trưởng thành/trải đời hơn ~24–26 một chút, chưa mịn matte clean-oil tuyệt đối (không lộ mặt nên tuổi chỉ đọc qua tay/cử chỉ — phóng khoáng đạt, tuổi không chứng minh được từ khung này); (b) DEF-2 cổ V chỉ ló vệt da + thân áo ren đỏ ở rìa trái trên, ren tay áo đọc rõ nhưng cổ V nhỏ không đọc chắc ở khung macro này; (c) DEF-7 far layer là vùng tối gần phẳng, nửa trên khung trống tối nhiều nên lớp xa yếu hơn FG/MG/BG; (d) ngón Tôi dưới vở ngoài ngón đỡ mép trước nhập bóng thành khối (vai phụ, grip vẫn thuyết phục). Không tay ma, không chữ/logo/watermark | **Giữ take v7** trong `06`, `ACCEPT_MINOR`, chờ owner duyệt; không trả về v6 (owner đã bắt lỗi v6) |

**Systemic:** macro tay KF01b qua nhiều vòng thiếu ngón cái (v2/v3/v5) rồi v6 anatomy vặn (owner bắt) — v7 là bản đầu tiên qua zoom đếm ngón độc lập với đủ 5 ngón một mặt phẳng + vở mỏng không trôi. Packet các macro tay sau vẫn phải khóa: mu tay một mặt phẳng, ngón cái đúng phía, khoảng hở không chạm, QA zoom đếm ngón trước khi trình owner.

## Producer log — update identity đèn đỏ 2026-12-29 (chưa QA độc lập, chưa PASS)

Identity chính: ảnh mẫu owner `~/workspace/user/media_library/image/image-56f1cc52.png` (Huyền lúc đó luôn; không copy tóc ướt/khuyên giọt/bố cục dọc, giữ tóc khô xõa + khuyên nụ tròn vàng nhỏ). Dấu vết thời gian rất nhẹ: mí hơi mệt, quầng cực nhẹ, má còn đầy, không già/nặng. Áo dài ren đỏ ôm eo cổ V nhỏ hở nhẹ, tay ren xuyên nhẹ; cử chỉ phóng khoáng đời, biểu cảm nhẹ tinh tế, anti-stage, 4 lớp FG mờ/MG/near BG/far BG, clean cinematic impressionist oil, 1920×1080 PNG. REGEN_PACKET từ brief 06/subframes, KHÔNG dùng ảnh cũ/fail làm refer (chỉ ảnh mẫu + board Quý/Người dẫn khi có nam). Producer tự soi contact sheet, KHÔNG tự PASS — chờ image-qa độc lập + owner duyệt. Chưa commit/push.

File mới vào take (7): `SC17-KF01a-v5.png`, `SC17-KF01d-v4.png`, `SC17-KF02a-v4.png`, `SC17-KF02c-v4.png`, `SC17-KF02g-v4.png`, `SC17-KF03a-v5.png`, `SC17-KF03b-v5.png`.

Giữ nguyên: `KF01b-v7` macro tay/vở không mặt; `KF02e` vở; `KF04a` Quý. Epilogue `END-03-v5.png` đã đúng identity mẫu từ vòng trước nên giữ nguyên, không gen lại.

## QA độc lập — update identity đèn đỏ 2026-12-29 (7 khung SC-17, section image-qa riêng, không phải producer)

> Full-size + zoom tay/khuyên, identity chính `image-56f1cc52.png`, khóa 06 đèn đỏ. **SC-17: PASS 1 / Minor 5 / Major 1 / Critical 0.** Chưa owner-approved, không commit/push.

| File | QA | Nhận xét (Fix Check + Director-Intent Regression) | Fix route |
|---|---|---|---|
| `SC17-KF01a-v5.png` | Minor DEF-6/2 | Mặt nghiêng đúng mẫu, stud; V khe sâu; 4 lớp rèm/ghế FG → Huyền MG → Quý cầm vở/giường near → người áo trắng viết bàn far — người thứ hai xa dễ đọc trùng Quý, owner/brief xác nhận vai | `ACCEPT_MINOR` nếu người xa là Tôi/narrator theo brief |
| `SC17-KF01d-v4.png` | **PASS** | Mặt đúng mẫu trẻ dấu vết nhẹ, V nhỏ khe nông đạt, khuyên chấm vàng nhỏ; zoom tay buông tay ghế 4 ngón + cái sau tay ghế hợp lý; FG vở mờ → Huyền MG → tường/bàn thờ near → cửa far, anti-stage | Chờ owner duyệt |
| `SC17-KF02a-v4.png` | Minor DEF-7/3 | Mặt nghiêng đúng mẫu, stud, V khe nhỏ; hai người cùng mặt phẳng bàn hơi stage dù có lá FG mờ + cửa far; zoom tay Quý đủ ngón nhưng da già/gân | `ACCEPT_MINOR` |
| `SC17-KF02c-v4.png` | Minor DEF-2 | Mặt đúng mẫu mệt nhẹ không già, stud; zoom tay buông 4 ngón dài + cái sau tay ghế; V mở rộng, áo satin thêu hơn ren; 4 lớp cửa FG → Huyền → giường/đèn near → cửa sổ far | `ACCEPT_MINOR` |
| `SC17-KF02g-v4.png` | Minor DEF-2/3/8 | Mặt đúng mẫu, stud; zoom hai tay phẳng trên bàn đếm đủ ngón hai tay, da tay sần; tay áo satin trơn lỡ ít ren, V khe sâu; lớp far teal yếu | `ACCEPT_MINOR` |
| `SC17-KF03a-v5.png` | **Major DEF-2** | Mặt cận đúng mẫu, dấu vết nhẹ; zoom tay trên vở 4 ngón + cái mép trái hợp lý. Nhưng **khuyên giọt ngọc rủ rõ ở cận mặt** (copy mẫu, khóa stud nụ tròn vàng nhỏ) + V mở sâu lộ ngực — lỗi focal, trái khóa đèn đỏ | `REGIONAL_INPAINT` khuyên thành stud một hạt + thu V nhỏ nông, giữ mặt/tay/vở; hoặc `REGEN_PACKET` |
| `SC17-KF03b-v5.png` | Minor DEF-2/3 | Mặt đúng mẫu, stud; zoom hai tay đan trong lòng đủ ngón hợp lý; V mở rộng sâu, tay áo lỡ; 4 lớp bàn/vở FG → Huyền → đèn/tường near → ban công far | `ACCEPT_MINOR` |

**Systemic SC-17:** V sâu/mở rộng + tay áo satin lỡ thay ren dài ở nhiều khung (Minor), khuyên giọt chỉ còn rõ ở KF03a (Major). Identity/dấu vết nhẹ đạt toàn batch.

## Producer log — sửa Major KF03a-v5 2026-12-29 (chưa QA độc lập, chưa PASS)

Intent-Lock Diff: KEEP mặt identity chính `image-56f1cc52.png` dấu vết rất nhẹ không già/nặng, tay trên vở, vở/bút/chén/đèn; CHANGE khuyên giọt ngọc rủ → stud nụ tròn vàng nhỏ một hạt, V sâu → V nhỏ nông. REGIONAL_INPAINT từ v5. **File mới vào take: `SC17-KF03a-v6.png` (1920×1080 PNG); producer tự soi: stud một hạt, V nhỏ nông, mặt/tay/vở giữ nguyên — KHÔNG tự PASS, chờ image-qa độc lập + owner duyệt.** Chưa commit/push.

## QA độc lập kiểm cuối — `SC17-KF03a-v6.png` 2026-12-29 (sửa Major v5)

> QA section ĐỘC LẬP (không phải producer, không gen/sửa/commit/push). Soi full-size 1920×1080 + zoom crop 3–4× khuyên tai / cổ V / tay trên vở đếm ngón + mặt, đối chiếu identity chính `~/workspace/user/media_library/image/image-56f1cc52.png` (chỉ identity; không copy khuyên giọt/tóc ướt) và khóa đèn đỏ (stud nụ tròn vàng nhỏ một hạt, áo ren đỏ cổ V nhỏ nông hở nhẹ tinh tế, dấu vết thời gian rất nhẹ không già/nặng, phóng khoáng đời, anti-stage 4 lớp, clean oil). Internal QA không phải owner duyệt.

**Kết quả: Minor DEF-3/8/2 — `ACCEPT_MINOR`, hết Major v5, chờ owner duyệt. PASS 0 / Minor 1 / Major 0 / Critical 0 (1 khung kiểm cuối).**

| File | QA | Fix Check (zoom) | Lỗi còn lại | Fix route |
|---|---|---|---|---|
| `SC17-KF03a-v6.png` | Minor DEF-3/8/2 | **Khuyên đạt:** zoom tai chỉ còn **một hạt stud tròn vàng nhỏ** sát dái tai, không giọt ngọc/không tua rủ như v5/mẫu identity. **Cổ V đạt:** zoom cổ V nhỏ, hẹp, nông, đỉnh V cao, chỉ hở vệt da cổ/xương đòn nhẹ, ren đỏ hai mép đọc rõ, không lộ ngực sâu/phô như v5. **Mặt/identity đạt:** đúng họ mẫu (oval dài, mày/mắt/mũi/môi, má còn đầy), mí hơi mệt + quầng cực nhẹ, đọc ~24–25 không già/nặng, biểu cảm nhẹ mắt khô nhìn lệch phải, môi khép. Bố cục anti-stage: chén FG phải mờ → vở/tay/bàn MG → Huyền tựa bàn phóng khoáng → đèn dầu/cửa chớp teal far BG, rèm đỏ trái; vở 0 chữ | **Tay chưa đếm chắc đủ 5:** zoom tay trên vở đếm rõ **4 đầu ngón** (3 ngón dài tách rõ có móng/khớp + 1 ngón tách phía dưới); ngón thứ 5 chỉ có thể khuất/nhập sau ngón trên cùng ở mép trái gần thân áo — occlusion khả thi ở tư thế úp tay nhưng zoom không chứng minh được, da mu tay/ngón hơi gân/nếp đọc trưởng thành hơn mặt. Thêm Minor: tóc xõa sợi bết bóng hơi đọc tóc ướt (mẫu identity không được copy tóc ướt; khóa tóc khô), da mặt bóng dầu nhẹ, môi đỏ đậm hơn son nhạt, mép V phía tóc che hơi mềm/nhòe do inpaint. Không chữ/logo/tay ma | `ACCEPT_MINOR` vào take chờ owner duyệt; không cần gen lại vì Major khuyên/V đã hết và tay không phải macro focal — owner quyết mắt cuối về tay/tóc ướt |

## Owner chọn A/B đèn đỏ — 2026-12-29

A = trước update identity, B = mặt Huyền mới theo ảnh mẫu. Take trong `06_COMIC_PAGE_DIRECTION.md` đã cập nhật, bản không chọn ngoài timeline giữ file không xóa:

- SC17-KF01a: **B** — `SC17-KF01a-v5.png`
- SC17-KF01d: **B** — `SC17-KF01d-v4.png`
- SC17-KF02a: **B** — `SC17-KF02a-v4.png`
- SC17-KF02c: **A** — `SC17-KF02c-v3.png`
- SC17-KF02g: **B** — `SC17-KF02g-v4.png`
- SC17-KF03a: **A** — `SC17-KF03a-v4.png`
- SC17-KF03b: **B** — `SC17-KF03b-v5.png`
