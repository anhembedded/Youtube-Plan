# IMAGE_QA_LOG — SC-18 Quý bạc (2026-12-29, chờ owner duyệt)

> QA section độc lập (không phải producer, không gen/sửa take). Đối chiếu `subframes/SC16-20.md` §SC-18 (đồng bộ `06_COMIC_PAGE_DIRECTION.md`), skill `youtube_plan_image_qa`, `assets/anchors/README.md`. Soi full-size từng file trên đĩa. Minor giữ, Major liệt kê gen lại. Internal QA không phải owner duyệt.

## Tổng hợp

- Nhịp gen: **11** (4 MASTER_KF 2048×1152: KF01a/02a/03a/04a + 7 NEW_IMG/EDIT_FROM_KF 1920×1080). Đúng danh sách file trên đĩa, không thừa/thiếu.
- Kết quả: **PASS 4 / Minor 7 / Major 0 / Critical 0** → **APPROVE BATCH (giữ toàn bộ, chờ owner duyệt)**.
- Khóa cảnh đạt toàn lô: **Huyền vắng mặt hoàn toàn 11/11**, `[NO-HUMOR ZONE]` 0 đùa, 0 hạt mưa procedural (chỉ hơi nước đọng kính), 0 chữ đọc được (nhãn chai trống), ghế trống làm vật chứng trung tâm, bookend mũ phớt KF01a sàn → KF04a phủi/nâng → KF04b đội rời đi.
- Anti-stage đạt: song cửa/ghế/bàn FG che khuất, hai người đàn ông lệch trục Z không hàng ngang, sáng xanh lạnh 4 giờ sáng chia phòng, không dollhouse. Quý plain mệt/bạc đúng khóa; Người dẫn vẫn bảnh hơn khóa plain ở KF02f/KF03d nhưng không lấn ai vì Huyền vắng mặt — Minor systemic, không chặn.

## Major — gen lại

Không có Major/Critical. Không khung nào phải gen lại theo QA độc lập; các Minor dưới đây giữ, owner quyết mắt cuối.

## Systemic (không chặn riêng từng khung, producer lưu ý về sau)

- **Sáng cửa sổ trôi về ban ngày** KF02a/KF03d: kính xám sáng rõ mái nhà ngoài, đọc sáng sớm hơn 4 giờ sáng; vẫn lạnh ẩm đúng mood nên Minor.
- **Người dẫn bảnh** KF02f/KF03d (profile hàm sắc) nối hệ thống SC16–17; Quý ngược lại plain nhất quán tốt.
- Ghế trống đổi kiểu nhẹ (mây đan KF01a/KF02a/KF02h → tay vịn cong KF04b) và chai bia trong suốt nhãn trống — Minor continuity đạo cụ.

## Bảng take

| Nhịp | Mode | Take | QA | Ghi chú |
|---|---|---|---|---|
| `SC18-KF01a` | MASTER_KF | `SC18-KF01a.png` | PASS | Song cửa mưa FG → ghế trống + 2 chai MG → Quý/Tôi tách hai phía BG, đồng hồ, mũ sàn phải; vắng Huyền trần trụi đạt master |
| `SC18-KF01b` | NEW_IMG | `SC18-KF01b.png` | PASS | Cửa gỗ khép + khe sáng lạnh chân cửa + cầu thang tối BG, ghế FG mờ; khóa tách Huyền khỏi phòng đạt |
| `SC18-KF02a` | MASTER_KF | `SC18-KF02a.png` | Minor | DEF-4 Minor: cửa sổ sáng như ban ngày, ghế trước kính hơi dàn cảnh tĩnh vật; FG bàn/chai/đèn tàn + ghế trống MG + mưa phùn BG đủ lớp |
| `SC18-KF02b` | EDIT_FROM_KF | `SC18-KF02b.png` | Minor | DEF-7 Minor: lưng ghế FG mờ chiếm lớn trái khung; Quý plain gục mỏi né ghế trống, sáng lạnh xiên đạt |
| `SC18-KF02f` | NEW_IMG | `SC18-KF02f.png` | Minor | DEF-1 Minor: Tôi bảnh mặt sáng thẳng; OTS vai/gáy Quý FG + mắt nguội thất vọng + kính mưa BG đạt |
| `SC18-KF02h` | EDIT_FROM_KF | `SC18-KF02h.png` | Minor | DEF-7 Minor: bố cục phòng gần rhyme master KF01a, hai người cùng pose tay đan; ghế trống giữa chia đôi thái độ vẫn kể rõ, không copy nguyên góc |
| `SC18-KF03a` | MASTER_KF | `SC18-KF03a.png` | PASS | Quý cận cúi sàn khô khan, vai Tôi FG mờ, tường ẩm lạnh; nước mắt si tình khô thành lý lẽ đạt, plain |
| `SC18-KF03d` | EDIT_FROM_KF | `SC18-KF03d.png` | Minor | DEF-1/4 Minor: Tôi profile bảnh, kính sáng sớm; chén trà nguội FG + quay mặt ra song cửa ướt đạt chán ngán |
| `SC18-KF03f` | NEW_IMG | `SC18-KF03f.png` | Minor | DEF-7/6 Minor: khung rất tối, ghế FG đen chiếm nửa trái, túi áo không đọc rõ tờ giấy cộm, tay 4 ngón rõ; tương phản ghế trống–túi áo vẫn gợi được |
| `SC18-KF04a` | MASTER_KF | `SC18-KF04a-v2.png` | Minor | v1 `SC18-KF04a.png` owner chỉ lỗi 3 tay (DEF-3 Major, QA vòng đầu chấm sót) → v2: đúng 2 tay/2 cổ tay (zoom đếm ngón, xem mục chấm lại dưới); DEF-7 Minor: hai tay kéo vành mũ khá đối xứng chính diện, không đọc động tác phủi bụi, chóp mũ chạm mép trên khung; bookend đội mũ che mắt + sáng lạnh 4 giờ sáng đạt, chờ owner duyệt |
| `SC18-KF04b` | EDIT_FROM_KF | `SC18-KF04b.png` | PASS | Quý đội mũ ngay ngắn lưng quay rời về cửa tối, tay ấn túi áo, ghế trống FG trái ở lại sáng lạnh; khép cảnh đạt |

## Kết luận

**APPROVE BATCH:** 11/11 giữ (PASS 4 + Minor 7), không gen lại, chờ owner duyệt mắt cuối. Không sửa take `06`, không commit.

## Vòng gu mới 2026-12-29 — không đổi

> Owner duyệt gu mẫu Huyền +3 phóng khoáng đời cho SC16–18. **SC-18 không đổi vì Huyền vắng mặt theo brief** (11/11 khung không có Huyền): không gen lại, không chấm lại, giữ nguyên 11 take hiện hành trong `06_COMIC_PAGE_DIRECTION.md` mục `Take SC-18`. QA độc lập ghi nhận trạng thái này; internal QA không phải owner duyệt. Không commit/push, không xóa file.

## Chấm lại `SC18-KF04a-v2.png` 2026-12-29 — Minor, chờ owner duyệt

> QA section độc lập riêng (không phải producer, không gen/sửa hình). Owner chỉ lỗi **3 tay** ở v1 `SC18-KF04a.png` (soi lại đúng: hai tay ôm mũ + một cổ tay/cánh tay thứ ba luồn dưới vành mũ — DEF-3 Major, vòng QA đầu chấm Minor là sót). Chấm v2 full-size 2048×1152 + zoom crop 2× từng tay đếm ngón, đối chiếu `subframes/SC16-20.md` §`SC18-KF04a`.

- **Fix Check (DEF-3): ĐẠT.** Đúng **2 tay, 2 cổ tay, 2 măng-sét trắng** hai bên vành mũ, không tay/cánh tay thứ ba. Tay trái khung: 4 ngón nằm trên vành mũ đếm rõ từng đầu ngón/móng, ngón cái khuất sau vành (hợp lý giải phẫu), khớp và cổ tay liền mạch. Tay phải khung: ngón cái quặp mép vành phía trước + các ngón còn lại ôm sau vành, ngón út khuất một phần ở rìa ngoài, không ngón thừa/dính. Tay mịn matte, trẻ hơn v1, hết gân già.
- **Director-Intent Regression Check: ĐẠT, có Minor.** Giữ đúng khóa: 1 mũ phớt xám bookend SC-01 đã đội lên, vành mũ hạ che hẳn mắt Quý (withhold đạt), vét than sẫm, Huyền vắng mặt, `[NO-HUMOR ZONE]`, sáng xanh lạnh 4 giờ sáng từ cửa sổ trái, 0 chữ, 0 particle bụi; nối tốt sang KF04b đội mũ rời đi. Trôi nhẹ so với brief: động tác đọc là hai tay kéo/chỉnh vành mũ xuống hơn là phủi bụi rồi nâng mũ, bố cục khá đối xứng chính diện (DEF-7 Minor), FG mép ghế/sàn mờ góc thấp không đọc rõ, chóp mũ chạm mép trên khung.
- **Verdict: Minor** (`ACCEPT_MINOR`, owner quyết mắt cuối) — không Major/Critical, không gen lại theo QA. Take trong `06_COMIC_PAGE_DIRECTION.md` mục `Take SC-18` đã đổi `SC18-KF04a` → `SC18-KF04a-v2.png`, ghi owner chỉ lỗi 3 tay ở v1, **chờ owner duyệt** (internal QA không phải owner duyệt). Tổng lô giữ PASS 4 / Minor 7 / Major 0. Không commit/push, không xóa v1.
