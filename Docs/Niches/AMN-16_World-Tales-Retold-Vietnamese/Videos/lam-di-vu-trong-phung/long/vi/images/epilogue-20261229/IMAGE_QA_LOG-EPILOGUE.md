# IMAGE QA LOG — Epilogue (`END`) — *Làm Đĩ*

> File này được `06_COMIC_PAGE_DIRECTION.md` §4 dẫn tới nhưng chưa có trên disk trước 2026-12-30; các vòng QA 2026-12-29 (`END-03-v1` Minor DEF-2/7, `v2` Minor DEF-1, `v4` Minor DEF-6, đều `ACCEPT_MINOR`) đã ghi trong bảng Take Epilogue của `06`, không chép lại ở đây để tránh hai nguồn sự thật.

## Producer round 2026-12-30 — Epilogue 2 lớp (chờ QA độc lập + owner duyệt, producer KHÔNG tự PASS)

Brief owner: bố cục như ảnh mẫu `image-c43b9743.png` — cận lớn Huyền một bên phải (~45% khung, mặt 3/4 đủ lớn đọc identity đúng tuổi), bóng xa quay lưng cùng trang phục giai đoạn đó đi vào không gian bên trái-trung, vùng trống tối bên trái cho chữ, không vẽ chữ/logo/watermark vào ảnh; tiền cảnh mờ che 1/4–1/3, 4 lớp sâu thật, ánh sáng thật chia sáng hắt da đúng màu không gian. Bổ sung owner trong vòng: `END-03` hở thêm một xíu so với bản hiện tại — cổ ren đỏ xẻ sâu xuống hơn, hở nhẹ phần ngực trên, vẫn tinh tế, không phô.

| File | Giai đoạn / ref identity | Producer tự thấy (không phải QA verdict) |
|---|---|---|
| `END-01-v2.png` | Hiện tại ~24–26, áo sẫm ôm nhật ký; ref `END-01-v1` + `ref-08` phụ | Bóng xa hơi lệch trái hơn trái-trung, vùng trái vẫn tối trống cho chữ; tay ôm vở đọc được ở full-size |
| `END-03-v6.png` | Làm đĩ, áo ren đỏ cổ V sâu hơn v5 một xíu hở nhẹ ngực trên; identity chính `image-56f1cc52.png` | Ánh đỏ trên má phải khá gắt (đúng khóa đèn đỏ chia sáng, QA/owner phán mức); candidate loại `END-03-v6-candA-rejected.webp` (bokeh đỏ góc dưới-trái + mặt gầy/mệt), `END-03-v6-candB-rejected.webp` (bóng xa lệch hẳn trái) |
| `END-05-v2.png` | Lấy chồng ~19–20, gấm đỏ rượu, búi rủ, dây chuyền vàng; giữ identity/trang phục `END-05-v1` owner nói đạt | Trang sức đọc rõ nhất dây chuyền; khuyên/trâm nhỏ, QA check "nhiều trang sức" |
| `END-07-v2.png` | Tân thời ~19–20, áo hồng tóc sóng (pilot khóa bố cục) | Tóc có sợi ướt nhẹ phía mưa quán, QA phán |
| `END-09-v2.png` | Học sinh áo trắng 16t, tóc thẳng khô, ôm sách; ref `END-09-v1` + `ref-02` | Vùng trái bóng râm tối cho chữ; candidate loại `END-09-v2-candA-rejected.webp` (trái sáng nắng) |

Tách hero 2.5D: `../hero-2.5d-20261229/END-01|03|05|07|09/` bằng `producer-separate-epilogue-2layer.py` (ISNet component cận = subject, bóng xa ở bg, fg polygon bokeh/rìa, VidKit `video-depth-prep`, bg harmonic inpaint không ghost mặt/thân), manifest đã cập nhật, lớp cũ backup `_backup-epilogue-pre2layer/`. Producer tự thấy: bg alone còn vệt sương mờ theo dáng cận, `END-05` mép thẳng fg cột trái lộ nhẹ ở preview shift.

Trạng thái: **chờ QA độc lập (section riêng, soi full-size + zoom mặt/tay/viền tóc/bg alone) và owner duyệt cả 5. Chưa owner-approved. Không commit/push/upload trong vòng này.**

## QA độc lập 2026-12-30 — Epilogue 2 lớp (section image-qa riêng, không phải producer)

Phương pháp: đọc skill `image-qa` + §4 Epilogue trong `06_COMIC_PAGE_DIRECTION.md`, mở full-size 5 ảnh 2048×1152 + ảnh mẫu bố cục `image-c43b9743.png` + identity `image-56f1cc52.png` + `END-03-v5.png` đối chiếu cổ V; crop zoom mặt/cổ/tay từng ảnh; kiểm tách lớp `../hero-2.5d-20261229/END-01|03|05|07|09/` gồm `bg-alone`, `preview-shift`, subject+fg đặt trên nền magenta soi viền tóc/halo. QA không gen/sửa ảnh, không commit/push. Internal QA không phải owner approval.

**Verdict tổng: REVISE 1 tách lớp (`END-03` Major lớp fg) — 5 ảnh gốc: 1 PASS / 4 Minor / 0 Major / 0 Critical; tách lớp: 0 PASS / 4 Minor / 1 Major.** Bố cục khóa đạt cả 5: cận lớn 3/4 phải ~40–45% khung, bóng xa quay lưng cùng trang phục trái-trung, vùng trái tối trống cho chữ, 0 chữ trong ảnh, 4 lớp sâu, tiền cảnh mờ che ~1/4–1/3, ánh sáng chia thật đúng màu không gian (không phẳng), biểu cảm nhẹ, nét mềm yếu–thách thức nằm ở nét mặt (không hất cằm/trừng mắt/cười khẩy/kịch).

| File | Verdict ảnh | DEF + lỗi cụ thể (full-size + zoom) | Fix route |
|---|---|---|---|
| `END-01-v2.png` | **Minor** | DEF-1/3/7. Đạt: áo sẫm ôm nhật ký, bóng xa cùng áo sẫm cầm vở trái-trung, trái tối cho chữ, sáng bình minh xanh chia tóc/mặt/tay. Minor: mặt đọc ~22–24 hơn là 24–26, quầng/viền mắt đỏ nhẹ + mắt hơi ướt nên thần thái buồn hơn "bình thản kiêu kỳ, mắt khô"; tay trên đủ ngón ôm vở nhưng tay dưới zoom đọc thành mảng mu tay không ngón, chỉ một mấu ngón cái thò dưới cổ tay trên (ngón còn lại bị vở/tay trên che — hợp lý vật lý nhưng ở macro hơi cụt). | `ACCEPT_MINOR` (owner phán tuổi/thần thái); muốn sửa tay thì `REGIONAL_INPAINT` vùng tay dưới, không gen lại cả khung |
| `END-03-v6.png` | **Minor** | DEF-4/6. Fix Check so v5: cổ V sâu hơn rõ một nấc, hở nhẹ ngực trên qua khe tóc, vẫn tinh tế không khe ngực/phô — đúng bổ sung owner. Identity cùng người với `image-56f1cc52.png` (oval mềm, mày mềm không xếch, môi đầy, má còn đầy, mí/quầng rất nhẹ, ~22–24), khuyên đúng 1 hạt stud vàng, sáng đỏ thật chia má/cổ/vai ren, bóng xa ren đỏ trái-trung, trái teal tối cho chữ. Minor: mảng đỏ trên má phải bão hòa gắt, mép chuyển hơi phẳng như vệt sơn (đúng khóa đèn đỏ nhưng owner phán mức); vài sợi tóc trán/má đọc hơi ẩm; 3 đèn lồng fg trên/phải/dưới-phải rất lớn, đèn trên chạm mép tóc (không che mặt). Không tay trong khung. | `ACCEPT_MINOR` |
| `END-05-v2.png` | **Minor** | DEF-2. Đạt: gấm đỏ rượu, búi rủ thấp bên phải, mắt trống không cười ~19–20, bóng xa cô dâu cùng gấm/búi vào cổng cưới trái-trung, sáng nến ấm chia mặt/cổ/gấm, trái tối cho chữ. Minor: "nhiều trang sức" chưa đọc đủ — rõ nhất dây chuyền vàng; khuyên giọt nhỏ, trâm/hoa cài tóc chỉ là đốm vàng trong búi, không vòng tay (không có tay trong khung); tóc quanh mặt xù/sợi xoăn lỏng, búi chưa gọn kiểu cô dâu; má hồng cam khá đậm; nến/hoa sáng ở mép trái giữa khung lấn nhẹ vùng chữ (dưới-trái vẫn tối đủ). | `ACCEPT_MINOR` (owner phán trang sức/búi; đây là bản giữ identity/trang phục v1 owner đã nói đạt) |
| `END-07-v2.png` | **PASS** | Không DEF chặn. Khớp mẫu bố cục nhất: cận hồng 3/4 phải ~19–20 tóc sóng, bóng xa áo hồng quay lưng vào phố mưa trái-trung, trái tối trống cho chữ, fg bokeh quán dưới-phải + rìa phải che ~1/4, sáng quán hồng ấm chia má/cổ/áo đối lập nền mưa teal lạnh, mắt nhìn chếch nhẹ tò mò, khuyên ngọc giọt. Vài sợi tóc trán hơi ẩm — hợp bối cảnh mưa/quán, không tính lỗi. Không tay trong khung. | — |
| `END-09-v2.png` | **Minor** | DEF-1/2. Đạt: áo trắng ôm sách, tóc dài thẳng khô (chỉ vài sợi trán), bóng xa áo trắng vào sân trường trái-trung, trái bóng râm rất tối cho chữ, fg lá nắng trên-phải, nắng lá chia mặt/áo trắng thật. Minor: mặt đọc ~15–16, mắt to/mi rõ/môi hồng nhẹ nên chưa hẳn "16t mặt mộc" (owner phán vừa hay non); zoom cổ áo thấy nút thắt kiểu cúc chéo ở cổ + nút hông; tay chỉ lộ đầu ngón cái dưới sách, ngón còn lại giấu sau sách (hợp lý, không đếm được); mảng tối trái gần đen và mép chuyển khá đứng, bóng xa nhỏ/xa hơn 4 ảnh kia. | `ACCEPT_MINOR` |

### Tách lớp hero 2.5D (`END-01|03|05|07|09`)

Điểm chung: `bg-alone` cả 5 **không còn ghost mặt/thân đọc được** (bóng xa giữ nguyên ở bg đúng thiết kế), nhưng cả 5 còn **vệt sương mờ loang màu theo dáng cận chiếm ~40–45% phải khung** — ở `preview-shift` subject che gần hết, chỉ còn quầng mờ nhẹ quanh tóc/vai; viền subject/tóc trên nền magenta sạch, không halo sáng rõ, sợi tóc mảnh hơi trong suốt ở mép (chấp nhận được trên nền thật). Lỗi riêng:

| Lớp | Verdict tách lớp | Lỗi cụ thể |
|---|---|---|
| `END-01` | **Minor** | Bg sương mờ dáng cận; fg polygon trái góc cạnh trên magenta nhưng `preview-shift` không lộ mép, shift sạch nhất nhóm cùng `END-09`. |
| `END-03` | **Major** | `preview-shift` lộ mép thẳng polygon fg đèn lồng ở 3 chỗ: mép ngang dưới đèn trên, mép dọc trái đèn phải, mép ngang trên đèn dưới-phải — đường cắt thẳng chạy qua vùng sáng đỏ, nhìn thấy ở kích thước preview, khi parallax thật sẽ lộ hơn. Cần tách lại fg (feather/mở rộng polygon theo quầng đèn, hoặc bỏ đèn fg khỏi lớp fg để ở bg) trước khi vào timeline. Ảnh gốc không lỗi này. |
| `END-05` | **Minor** | `preview-shift` lộ nhẹ mép chéo fg cột trái (đúng producer tự thấy) + mép dọc cột phải; `bg-alone` còn đốm tối/vàng dư búi tóc sau cột phải (ghost búi, không phải ghost mặt) — trong shift bị búi/cột che gần hết, còn đọc như tóc phụ sau búi. |
| `END-07` | **Minor** | `preview-shift` thấy vệt ngang mép fg bokeh dưới-phải cắt qua vai/áo hồng; bg sương hồng mờ dáng cận. |
| `END-09` | **Minor** | Bg sương sáng dáng cận rõ nhất nhóm (nền nắng) nhưng shift sạch, không ghost mặt/thân; mép chéo fg lá trên-phải lộ rất nhẹ sau đầu. |

Trạng thái: **chờ owner duyệt cả 5 ảnh (4 Minor `ACCEPT_MINOR` chờ owner phán gu) + producer sửa tách lớp fg `END-03` (Major) rồi QA lại riêng lớp đó. Chưa owner-approved, chưa timeline-ready cho `END-03` tách lớp. Không commit/push/upload trong vòng QA này.**

## Producer fix 2026-12-30 — tách lớp fg `END-03` (sau QA Major mép thẳng polygon; chờ QA lại, producer KHÔNG tự PASS)

Ảnh gốc `END-03-v6.png` không gen lại, không sửa (sha256 `73d4e6b8…ece` giữ nguyên, khớp `master_sha256` trong depth-report). Chỉ tách lại lớp trong `../hero-2.5d-20261229/END-03/` bằng `producer-separate-epilogue-2layer.py END-03` (script nay chạy lọc theo code, bỏ phụ thuộc cv2, model ISNet ở `~/workspace/.models/`).

Cách sửa: bỏ 3 polygon fg cắt thẳng qua đèn. Fg mới = ellipse mềm theo từng đèn (trên/phải/dưới-phải, phủ lõi đỏ + quầng) nhân cổng độ đỏ `R − max(G,B)` (đèn dưới-phải ngưỡng cao hơn để không ăn ren vai), feather dải ellipse 0.85–1.18 (~50–100px) + blur sigma 8, nên mép fg cong theo quầng đèn, không còn đường thẳng. Subject giữ tóc dưới quầng đèn (chỉ cắt nơi fg gần đặc lõi đèn để không để lại vệt đỏ ghost), sub cov 0.33 → 0.358; fg cov 0.113 → 0.092. Bg inpaint harmonic lại theo hole mới (sub|fg giãn 15px), bóng xa giữ ở bg. Bản polygon cũ backup `_backup-end03-prefgfix-20261230/`.

Producer tự kiểm (không phải verdict): `END-03-preview-shift.jpg` (bg−12/sub+10/fg+22) không còn mép thẳng ở cả 3 chỗ QA chỉ (dưới đèn trên, trái đèn phải, trên đèn dưới-phải), thử thêm shift gấp đôi vẫn mềm; `END-03-bg-alone.jpg` không ghost mặt/thân đọc được, còn vệt sương mờ dáng cận như nhóm (Minor đã biết); subject+fg trên nền magenta viền tóc sạch, silhouette đèn tròn feather; composite đứng yên so ảnh gốc mean |diff| 0.92. Manifest (`manifest.json`/`manifest.md`), `epilogue-2layer-separate-report.json` (merge, 4 code kia giữ nguyên), contact sheet epilogue 2 lớp đã cập nhật.

Trạng thái: **chờ QA độc lập lại riêng lớp fg `END-03` + owner duyệt. Chưa timeline-ready cho tới khi QA lại đạt. Không commit/push/upload trong vòng fix này.**

## QA độc lập lại 2026-12-30 — riêng tách lớp fg `END-03` sau producer fix (section image-qa riêng, không phải producer)

Phương pháp: mở full-size ảnh gốc `END-03-v6.png` (2048×1152, sha256 `73d4e6b8…ece` — không đổi), `END-03-preview-shift.jpg`, `END-03-bg-alone.jpg`, `END-03-layer-sheet.png`; crop zoom 3 vùng đèn ở preview-shift và ở composite/shift dựng lại full-res (kể cả shift gấp đôi mức preview để thử biên); đặt subject/fg riêng trên nền magenta soi viền tóc/silhouette đèn + xem `END-03-fg-mask.png`; composite đứng yên bg+subject+fg so ảnh gốc (mean |diff| 0,90, p95 = 4). QA không gen/sửa ảnh, không commit/push. Internal QA không phải owner approval; verdict ảnh gốc `END-03-v6.png` Minor ở vòng trước giữ nguyên, vòng này chỉ chấm tách lớp.

**Verdict tách lớp `END-03`: Minor (`ACCEPT_MINOR`) — Major mép thẳng polygon fg đã đóng.** Cả 3 chỗ QA vòng trước chỉ đều hết đường cắt thẳng: (1) mép dưới đèn trên nay là cung mềm theo quầng đèn, zoom preview lẫn shift gấp đôi không thấy đoạn ngang thẳng, chỉ còn vệt tua đèn tối dọc giữa khung như ảnh gốc; (2) mép trái đèn phải cong tròn feather, không còn mép dọc, còn ít đốm bokeh vàng nhạt bám rìa trái đèn (đọc như quầng sáng, không thành đường cắt); (3) mép trên đèn dưới-phải là vòm mềm phủ qua vai ren, không còn mép ngang, zoom thấy cung bóng tối mảnh ở vai trái đèn nhưng cong theo đèn và có sẵn trong ảnh gốc. `fg-mask` xác nhận 3 silhouette ellipse feather, không còn đa giác góc cạnh.

Minor còn lại (cùng mức nhóm `END-01/05/07/09`, không chặn timeline): `bg-alone` không ghost mặt/thân đọc được, bóng xa giữ nguyên ở bg, nhưng còn vệt sương mờ loang màu theo dáng cận chiếm phải khung và vài sợi tóc mảnh đỏ còn sót dọc mép trái vùng sương — ở mức shift preview bị subject che, đọc như tóc bay/sương phố đèn; dựng shift gấp đôi mức preview thì vệt sương lộ thành mảng nâu mờ trái tóc và giữa tóc–đèn phải, nên giữ biên độ parallax trong khoảng preview/depth-report, không đẩy xa hơn. Viền tóc subject trên magenta: mặt/cổ sạch, không halo sáng; mép tóc trái/phải và đuôi tóc dưới-trái hơi răng cưa, sợi mảnh bán trong suốt (trên nền thật đọc là tóc tơ, không lộ viền cắt), subject còn mang theo mảng đèn đỏ nhỏ sau đỉnh đầu trái và vệt tua đỏ dọc cạnh tai — ở preview vẫn dính tự nhiên với tóc, chỉ lộ khi soi magenta. Composite đứng yên khớp ảnh gốc ở full-size; khác biệt chỉ ở dải feather: đèn trên mềm/tràn nhẹ hơn một chút qua tóc, bokeh vàng cạnh đèn phải mờ/sương hơn ảnh gốc, đèn dưới-phải gần như trùng.

Trạng thái: **tách lớp `END-03` đạt Minor `ACCEPT_MINOR`, ngang 4 lớp còn lại, đủ vào timeline trong biên độ parallax đã preview; vẫn chờ owner duyệt cả bộ Epilogue (chưa owner-approved). Không commit/push/upload trong vòng QA lại này.**

- Owner duyệt 2026-12-30 (“OK tốt”): 5 chân dung 2 lớp END-01-v2, END-03-v6, END-05-v2, END-07-v2, END-09-v2 là take hiện tại.
