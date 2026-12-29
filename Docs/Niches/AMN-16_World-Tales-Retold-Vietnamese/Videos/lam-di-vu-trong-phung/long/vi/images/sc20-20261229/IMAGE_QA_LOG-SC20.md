# IMAGE_QA_LOG — SC-20 Bình minh (2026-12-29, chờ owner duyệt)

> QA section độc lập (khác producer, chỉ review, không gen/sửa ảnh, không commit/push). Đối chiếu `06_COMIC_PAGE_DIRECTION.md` take SC20 + `subframes/SC16-20.md` §SC-20, skill `youtube_plan_image_qa`, khóa owner: anti-stage/4 lớp thật, bình minh có hướng/light split (không phẳng trung tính), Huyền ren đỏ KHÔNG xuất hiện SC20, người dẫn plain, vở mỏng sờn 0 chữ, tay đủ ngón (zoom đếm macro), đèn đỏ đã tắt, 0 chữ/credits trong tranh, KF05a màn tối sạch không chữ. Soi full-size 10/10 file take + crop zoom 2× tay KF03a/KF03g, phố KF02a. Minor giữ, Major bắt gen lại. Internal QA không phải owner duyệt.

## Tổng hợp

- **PASS 5 / Minor 5 / Major 0 / Critical 0** → **APPROVE BATCH (giữ toàn bộ, chờ owner duyệt)**.
- Khóa đạt toàn lô: Huyền vắng mặt 10/10 (không ren đỏ, không bóng Huyền); bình minh có hướng rõ từ phía cửa sổ/phố, split phòng tối ↔ phố sáng mạnh ở KF01a/01c/02a/03g/04d, không khung phẳng; anti-stage đạt (rèm/shutter/bệ cửa/mái ngói FG che lớn mờ, phố MG, trời/mái xa BG khác scale-focus-light); 0 chữ biển hiệu/credits; KF02a đèn lồng đỏ FG đã tắt nguội đúng bookend; KF05a màn tối dịu sạch 0 chữ đúng dark-plate.
- Systemic Minor: người dẫn bảnh ở KF02a (nối hệ SC16–19); phố xa lọt dấu xe máy hiện đại (KF02a zoom thấy biển số/đèn hậu đỏ, KF03b chấm xe đỏ) — nhỏ ở full frame, Minor, producer lưu ý negative lock phương tiện khi gen phố về sau; vở ở KF01c/03g/04d dày bìa sẫm hơn vở mỏng KF03a (continuity đạo cụ nhẹ); tay macro KF03a gân/già hơn ~24–26t.

## Major — gen lại

Không có Major/Critical. Không khung nào phải gen lại theo QA độc lập; các Minor dưới đây giữ, owner quyết mắt cuối.

## Bảng take

| Frame | Mode | Take | QA | Ghi chú |
|---|---|---|---|---|
| `SC20-KF01a` | MASTER_KF | `SC20-KF01a.png` | PASS | Rèm/bàn/vở FG tối trái → lưng người dẫn + khung cửa MG → phố xe kéo/gánh hàng/chim sẻ/mái ngói BG; bình minh tràn ngược vào phòng tối, split mạnh, 0 chữ, không Huyền |
| `SC20-KF01c` | NEW_IMG | `SC20-KF01c.png` | Minor | DEF-6 Minor: thêm chén trà/bút mực ngoài brief, vở FG to dày bìa sẫm. Đạt: song cửa chia trong/ngoài, rèm trắng FG phải, nắng sớm xiên gáy vở, phố xe kéo xa |
| `SC20-KF02a` | MASTER_KF | `SC20-KF02a.png` | Minor | DEF-1/6 Minor: người dẫn profile bảnh trẻ hơn khóa plain; zoom phố xa thấy xe máy/biển số/đèn hậu đỏ lọt thời. Đạt: đèn lồng đỏ tắt nguội FG trái che lớn, cầm vở bước tới vệt nắng, split dawn mạnh |
| `SC20-KF03a` | MASTER_KF | `SC20-KF03a.png` | Minor | DEF-3 Minor: tay macro gân nổi/già hơn ~24–26t; zoom đếm ngón grip hợp lý (tay trái ngón cái + ngón dưới gáy vở + đầu ngón dưới, tay phải ngón cái + 2 ngón, còn lại khuất sau vở, không ngón thừa/dính). Vở mỏng gáy chỉ sờn 0 chữ, bệ cửa FG mờ, phố bokeh BG đạt |
| `SC20-KF03b` | EDIT_FROM_KF | `SC20-KF03b.png` | Minor | DEF-7/6 Minor: rhyme gần KF03a (tay/vở/bệ cửa) chỉ mở rộng phố + tilt; chấm xe đỏ xa nghi xe máy. Đạt: hai cánh cửa mở, mái ngói/chim sẻ/xe kéo BG, dawn có hướng |
| `SC20-KF03e` | NEW_IMG | `SC20-KF03e.png` | PASS | Tường/cành FG mờ trái → cửa gỗ khép hờ khe sáng MG → dãy hiên sâu sương BG; nắng sớm xiên mặt gỗ/nền gạch, không người, 0 chữ |
| `SC20-KF03g` | EDIT_FROM_KF | `SC20-KF03g.png` | Minor | DEF-3/6 Minor: zoom tay đọc 4 ngón (cái + 3 ngón trên bìa, út khuất/dính sau ngón áp út), vở dày hơn KF03a. Đạt: khép vở bên cửa sáng, chim sẻ trên bệ, split phòng tối/phố sáng, 0 chữ |
| `SC20-KF04a` | MASTER_KF | `SC20-KF04a.png` | PASS | Mái ngói FG mờ góc trái + cành cây → mái phố/xe kéo/gánh hàng MG → trời bình minh nửa trên BG; nắng vàng-xanh có hướng, 0 chữ/credits |
| `SC20-KF04d` | EDIT_FROM_KF | `SC20-KF04d.png` | PASS | Vở khép cạnh cửa sổ hạ sáng, negative space tối sạch lower-third cho chữ hậu kỳ, 0 icon/UI/chữ trong tranh, vệt sáng dịu chạm gáy vở |
| `SC20-KF05a` | MASTER_KF | `SC20-KF05a.png` | PASS | Màn tối dịu sạch, dư ảnh hổ phách-lam mờ trung tâm, 0 chữ/credits/UI-922, đúng deliberate-static dark-plate chờ crossfade Epilogue |

## Kết luận

**APPROVE BATCH:** 10/10 giữ (PASS 5 + Minor 5), không gen lại, chờ owner duyệt mắt cuối. Không ghi owner-approved, không commit/push.


## Owner duyệt — 2026-12-29

Owner duyệt toàn bộ take SC20 (10 hình) ngày 2026-12-29. Trạng thái take trong `06_COMIC_PAGE_DIRECTION.md` đã cập nhật thành owner duyệt 2026-12-29.
