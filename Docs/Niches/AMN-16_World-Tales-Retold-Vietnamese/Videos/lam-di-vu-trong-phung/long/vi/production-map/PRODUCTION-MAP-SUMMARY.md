# Production Map Summary — Làm Đĩ AMN-16 (script khóa 348T)

- **Baseline:** script khóa `SCRIPT-REVISION-2026-12-24.md` 22 cảnh/T001–T348, 12.636 từ, nghỉ 237,85s, runtime ước tính **88:12** ở 150 từ/phút (94:13 ở 140, 82:56 ở 160; chưa tính nhạc mở/kết và khoảng hình ngoài nghỉ khóa).
- **Script SHA-256:** `e3945394230b6d287e453f12dd9024dd8e288fff1618413f2eb14e78243ecf15` — không sửa script/manifest trong đợt map này.
- **Deliverable:** `PRODUCTION-MAP-348T.csv` + `.json` (348 dòng/entry), `SCENE-VISUAL-PACKETS.md`, `PRODUCTION-WORKFLOW.md`, `validate_production_map.py`; 05b ở `../05b_VOICE_PRODUCTION.md`, script khóa ở `../SCRIPT-REVISION-2026-12-24.md`, manifest ở `../voice-manifest/` (không bản 05b trùng trong production-map).
- **Chưa làm:** chưa gen voice/hình/âm thanh; `05_SCRIPT.md` cũ chưa ghi đè/canonical hóa. PC gen voice theo `../05b_VOICE_PRODUCTION.md` + `../SCRIPT-REVISION-2026-12-24.md` + `../voice-manifest/`, gen mới đủ 348/348, không reuse. Phần hình làm sau inventory audit/storyboard pilot.

## 1. Hình: visual beat và asset decision

- **294 master visual beat** cho 348 T (không gen 348 ảnh máy móc, cũng không tuyên bố 294 ảnh gen mới). Master điện ảnh sống 8–12s bằng establishing-push/profile-drift/pan/memory-pull/pull-back/macro/quiet-hold/ending-hold, tiền cảnh bokeh/mưa/bụi, focal shift; refresh mắt mỗi 3–5s bằng cut/inset/cận vật chứng/tay/gương/bóng/hậu cảnh. Cột `refresh_subbeats_est` + `visual_moment_plan` ghi số refresh moment ước tính trong beat; refresh moment tái dùng crop/inset trước, không mặc định gen riêng.
- Phân bổ beat/cảnh: 01:13, 02:9, 03:11, 04:23, 05:18, 06:15, 07:17, 08:19, 09:20, 10:26, 11:10, 12:17, 13:6, 14:14, 15:12, 16:9, 17:11, 18:8, 19:8, 20:13, 21:9, 22:6.
- Asset decision theo **beat**: adapt_candidate 141, needs_inventory_match 99, regen_candidate 52, new_gen 2. Theo **dòng T**: adapt 163, needs_inventory_match 123, regen 60, new_gen 2.
- **Không phóng đại tái dùng:** chưa audit khớp từng hình Drive/repo register với beat mới. `old_asset_candidate` chỉ là category cảnh cũ + register local (`full-redo/asset-register.md`, `insets-manifest.tsv`) cần inventory audit ở cổng sau. Hai beat new_gen chắc chắn là T201 Tân trả sách không mở trang và T244 phòng đợi ga cả ngày — beat mới của script khóa, asset cũ không có tương đương trực tiếp.
- Hình làm phần thoại không nói, không minh họa literal từng câu, không album cưới/catalog/pose trực diện khóc. Qua vai/profile/lưng/gương/bóng/tiền cảnh mờ/hậu cảnh sâu/khoảng trống âm/cận vật chứng.
- `image_gen_brief` trong map là brief sản xuất để storyboard pilot tinh chỉnh, chưa phải prompt gen cuối từng beat; gen thật phải đính anchor + master canonical cũ + style refer, không gen chay bằng chữ.

## 2. Voice theo vai và reuse audit

| Vai | T | Từ | ~Thời lượng gồm pause | Cast |
|---|---:|---:|---:|---|
| HUYỀN | 100 | 2098 | 14:56 | Ngọc Huyền `SlIbvAdjmZF2ISXRI3SJ` ứng viên* |
| NGƯỜI DẪN | 104 | 6691 | 46:15 | Minh Khoi `dav7nvaxqXX8sgyuguxt` ứng viên* |
| QUÝ | 6 | 99 | 0:44 | Hoàng Sơn `iR5k1BKfxyFKNJ628A79` ứng viên |
| VỢ NGƯỜI KỂ | 1 | 13 | 0:06 | unassigned |
| BẠN GÁI | 5 | 97 | 0:41 | unassigned |
| MẸ HUYỀN | 15 | 205 | 1:30 | Ms Quin `W1EobEchs73BviCXuqmA` ứng viên |
| CHA HUYỀN | 13 | 271 | 1:55 | unassigned |
| BÀ HAI | 3 | 84 | 0:35 | unassigned |
| LƯU | 23 | 492 | 3:29 | unassigned |
| BẠN TRỌ | 1 | 30 | 0:13 | unassigned |
| KIM | 20 | 691 | 4:48 | unassigned |
| KHÁCH | 2 | 42 | 0:18 | unassigned |
| TÂN | 11 | 364 | 2:33 | unassigned |
| NGƯỜI HẦU | 1 | 25 | 0:10 | unassigned |
| BÀ CHỦ SÀI GÒN | 15 | 605 | 4:11 | unassigned |
| KHÁCH GIẢNG LUÂN LÝ | 2 | 50 | 0:21 | unassigned |
| KHÁCH LÀM THƠ | 1 | 26 | 0:11 | unassigned |
| BÀ CHỦ HÀ NỘI | 10 | 280 | 1:58 | unassigned |
| KHÁCH HÀ NỘI | 1 | 17 | 0:07 | unassigned |
| DUYÊN | 7 | 123 | 0:53 | unassigned |
| THẦY THUỐC | 1 | 21 | 0:09 | unassigned |
| BẠN GÁI CŨ | 1 | 6 | 0:03 | unassigned |
| HUYỀN · ĐỌC NHẬT KÝ | 5 | 306 | 2:08 | Cùng voice Huyền, settings riêng |

- *Xung đột cast cần owner chốt ở Scratch: 05b Rev 5 cũ ghi NGƯỜI DẪN test Ngoc Ngan / HUYỀN test Momo (thay Minh Khoi/Ngọc Huyền) nhưng không Voice ID. 05b mới giữ 4 ID `voices.json` làm ứng viên kế thừa có điều kiện, PASS cũ không kế thừa; vai còn lại unassigned. Model/settings đề xuất eleven_v4/vi, stability 0.42/similarity 0.78 chờ owner duyệt.
- **Reuse audit (tham khảo) + owner chốt gen mới đủ 348:** exact text + speaker tương thích giữa voice cũ 236 câu và script khóa chỉ **6/348 T** (T010 QUÝ=Old T003, T025 HUYỀN=Old T022, T026 MẸ=Old T024, T041 CHA=Old T037, T119 MẸ=Old T075, T120 HUYỀN=Old T076), ~60/12.636 từ = 0,47%; near-match T028/T039 khác chữ. **Owner chốt không thử dùng lại 6 exact: gen mới đủ 348/348 T**, không reuse file voice cũ, không A/B reuse, để đồng nhất cast/settings/Request Stitching/loudness. Toàn bộ 236 file cũ chỉ tham chiếu tông/audition, không vào timeline bản khóa. Scratch A/B cast/tag/phát âm/chuyển tông vẫn là cổng trước full batch/Tier C. Chi tiết ở 05b §5/§5a.
- Scratch A/B ≤10 take: **T002, T007, T084, T101, T149, T183, T200, T252, T326, T347** (phủ 5 tag family dryly/thoughtful/sober/measured/confident, vai chính, phát âm, chuyển tông). Reserve: T004, T051, T202 câu Pháp, T265, T291, T299, T337.
- Cảnh voice thử ưu tiên: 01 hook/hài xin phép, 05 trà/đồng thuận vụng, 06 gợi tình không rên thở, 08 tự hại sober, 10 Kim Âu hóa/Tân ngọt, 15 hài đen khách luân lý, 16 cười bằng mắt/montage, 20 nhật ký dày, T347 sắc lạnh 191 từ. LONG-T 101 T >45 từ hoặc >20s ghi ở 05b §5; deviation D-212 giữ 1 T = 1 file, sub-split phải duyệt riêng + manifest revision.
- Guardrail đã chạy trên 05b target: `check_voice_acting.py` **WARN 0 fail/1 warn** (tag 74/348=21,3% dưới reference 25–50% advisory; không tăng tag máy móc). `check_voice_sync.py` còn **2 finding parser**: T202 text drift do payload phiên âm tiếng Pháp theo glossary §2 checker không hoàn phiên âm, và `--script` báo 0 `Lời dẫn` blocks vì script khóa dùng format Txxx + block `>` khác parser 05_SCRIPT cũ. Filename mismatch §3b/§4 đã sửa về 0. Validator nội bộ production map kiểm thay thế text/hash/file; không sửa script khóa để vừa parser.

## 3. Âm thanh: reconcile ElevenLabs P0/P1/P2 theo 22 cảnh

Spec cũ `ELEVENLABS-AUDIO-UPGRADE-PC.md` viết cho 64 cảnh; map này reconcile sang 22 cảnh/348T, không bê bảng gap cũ máy móc. Bốn lớp bắt buộc: ambience bed qua cut, Foley đồng bộ vật chứng, nhạc diegetic trong cảnh, score/motif duck dưới thoại. Nguồn âm nhìn thấy phải nghe thấy; vùng lặng vẫn room tone nhẹ trừ màn đen/trang trắng ngắn.

| Ưu tiên | Asset | Cảnh/T dùng chính | Đoạn nghe duyệt |
|---|---|---|---|
| P0 | SFX-86 mưa mái ngói, SFX-87 mưa cửa sổ/giọt hiên, SFX-88 mưa phố ướt, SFX-89 sấm xa | 06 T092–T112; SFX-88 ở 13 vòng cửa bếp, 22 phố ướt | Cảnh 06 trọn: mưa qua cut, then cửa, sáng rút mưa |
| P0 | BGM-43 nhạc cưới diegetic, SFX-90 khách cưới/ly tách | 09 T156–T181 tiệc cưới | Cảnh 09: nhạc/khách đối lập room tone phòng tân hôn + nhẫn |
| P0 | SFX-91 room tone nhà ngày, SFX-92 phòng đêm | 01–03, 05, 07–09, 12, 14, 16, 18–22 | Vùng lặng cảnh 08/19/20 không im chết |
| P0 | SFX-93 phố/tàu điện, SFX-94 quán cà phê (nếu dựng beat cà phê), SFX-95 sân trường, SFX-96 jazz đèn đỏ muffled | 02 trường; 04/10/13/14/18 phố; 01/14–17/19/21 đèn đỏ | Đèn đỏ cảnh 15/16: jazz muffled dưới thoại, bếp sau lặng hơn |
| P1 | BGM-44 parlor/khiêu vũ muffled, SFX-97 khách parlor/ly rượu | 03 xa ngoài cổng cuối cảnh; 10 tiệc nhà Kim; 15 phòng khách | Cảnh 10 parlor + Kim mắng tiếp mặn mà |
| P1 | SFX-98 bếp, SFX-99 bình minh/chim, SFX-100 ga, SFX-101 nhẫn trên gỗ, SFX-102 guốc, SFX-103 cửa/then, SFX-104 thư giấy, SFX-105 kéo vải, SFX-106 ô tô 1930s, SFX-107 sổ nợ/tiền/cân | 17 bếp chè; 22 bình minh; 08/13/16 ga; 09/12/13 nhẫn; 05 guốc mẹ; 06/21 cửa; 08/12 thư; 08 đo áo; 10/11 ô tô; 13–16/19 sổ nợ | Ga cảnh 13; bếp chè 17; nhật ký 20 Foley bút/giấy/đèn dầu |
| P2 | SFX-108 tiệm may, SFX-109 tiệm vàng/cân, SFX-110 hành lang đêm, SFX-111 quạt giấy/sổ bà chủ, SFX-112 gió lá bàng, BGM-45 motif nhật ký | 04 tiệm may; 13 bán hồi môn; 06/19 hành lang; 15 bà chủ; 02 sân trường; 20/22 nhật ký | Chỉ gen sau khi P0 đoạn mưa/cưới/đèn đỏ được owner nghe duyệt |

- PC gen **P0 trước**, dựng đoạn nghe duyệt mưa 06 / cưới 09 / đèn đỏ 15–16 cho owner; PASS mới gen P1/P2 full. Gain theo LUFS đo thật, voice diễn viên chuẩn hóa ngang người dẫn ~−19,8 LUFS giữ 50% deviation, BGM to hơn nhưng sidechain duck ~4,5dB dưới thoại, master −14 LUFS/true peak ≤−1 dBTP ở mix. Map chỉ ghi nhu cầu/QC, không chốt gain cảm tính.

## 4. Hình ảnh: anchor và costume continuity

- **Huyền:** 16 áo dài trắng tóc đen dài xõa trong trẻo; 19 áo lụa hồng tóc sóng dài son đỏ giày cao gót đầu tiên; cưới ~20 áo gấm đỏ rượu nhẫn rộng; đèn đỏ ~22 áo dài đỏ sẫm xõa dài son đỏ mắt khô. Luôn đẹp thanh tú yêu kiều phóng khoáng, tóc đen dài qua vai mọi giai đoạn, mặt đúng tuổi; mệt/mất địa vị được, xấu/hốc hác/già/tóc ngắn không. Đi dạo đời thường không mặc áo đèn đỏ; ở nhà áo cánh/bà ba quần lụa, ra phố/tiếp khách/cưới/đèn đỏ áo dài.
- **Quý ~25** khung mở (lớp trên hơn Huyền 3 tuổi): vest đen cũ hơi đậm mặt tròn, sổ tay thơ tám khổ kẹp trang cuối, mũ rơi không nhặt. **Lưu ~24** anchor owner `09-luu-anchor-owner.png`: áo dài the đen, quần trắng, gile sờn, gầy hiền lặng ôm sách sờn; tự trọng nghèo, không thiếu niên/đại gia.
- **Kim** ~35–40 không ria/không kính, vét Tây răng vàng mặt bóng rượu tự mãn, chăm vợ vụng. **Tân** mặt thường 40–45, vét trắng nhẫn kim cương tay trái, hào hoa từ thái độ ngọt trơn, không tài tử/jawline. **Bà chủ Sài Gòn/Hà Nội** ~45 áo đen plain sắc sảo, hai mặt khác nhau, không đẹp cạnh Huyền. **Cha** khăn xếp đen/áo dài kem/gile đen/gậy/kính tròn/râu dê muối tiêu. **Mẹ** ~48 áo đen cam chịu khác hẳn **bà hai** ~28 trẻ sắc sảo không giống Huyền. **Duyên** gái mới plain, không cạnh Huyền. Chỉ Huyền đẹp nổi bật, nữ phụ plain.
- Anchor refs từng dòng ở cột `anchor_refs` (01 Huyền 4 giai đoạn, 02 Quý, 03 người kể, 04 cha, 05 mẹ, 06 bà hai, 07 Kim, 08 Tân plain, 09 Lưu owner, 10 bà chủ type, 11 cưới Kim–Huyền, 12 Huyền đèn đỏ, 14 người hầu). Gen/gen lại bắt buộc đính anchor + master cũ + style refer.
- Phong cách: sơn dầu lãng mạn giàu chi tiết, ánh sáng điện ảnh mềm hổ phách–teal, **mặt/tay mịn sáng matte, impasto chỉ vải/rèm/gỗ/nền**; full-bleed 16:9, không UI giấy kem/panel/dải phụ đề, phụ đề overlay lower-third hậu kỳ, cấm pad/nén/bóp méo tranh. Grain trần 0,015, zoom mặt tối đa 1,06, không sharpen/clarity. Mặt sần gen lại tấm nguồn.
- Hình nóng reach-safe: bóng vách/gương/tay/son cổ áo/kính mờ/vật chứng; không zoom ngực/eo/hông, không áo sheer focal, voice không rên/thở gợi dục. Cảnh 06 chi tiết tinh tế, cụm Kim/Tân chỉ ô tô cánh đồng chi tiết. Đóng gói reach-safe giữ nghệ thuật/chấp nhận limited ads: title/thumbnail nhật ký/sổ nợ/nhẫn rộng/cánh cửa/đôi đũa, không cleavage/lưng hở focal/18+.

## 5. Rủi ro QC

- **06** gợi tình/đồng thuận: T101/T102 nguyên văn owner, hình bóng/tay/son, voice measured không gợi dục. **08** tự hại: review độc lập trước gen voice/hình, không phương thức/lãng mạn hóa/đổ tội duy nhất. **09** bệnh Kim: ám chỉ phong tình, không triệu chứng/kết luận lây truyền, Kim đa chiều cháo hành.
- **10/11** ngoại tình/sex-appeal: nói sơ tủ gương/picnic, chi tiết duy nhất ô tô; Tân trả sách tạo niềm tin, không villain lộ liễu. **13** ga/bán hồi môn: timeline cả ngày, một vé, vòng ngọc giữ bằng chứng không bán. **14–17** nợ/nhà chứa: chuỗi 38→37,5→37→36,5→35→34, ba đồng tiền riêng/chè mấy hào, alias Hồng ≠ Duyên.
- **18** bệnh/kỳ thị: chỉ đạo đức xã hội, thầy thuốc không nhìn mắt, bạn cũ nhầm người. **20** nhật ký dày ~4:43 + T347 191 từ: nghe voice thật kiểm nhịp câu dài. **21–22** khung/T347: thơ sổ tay, mũ không nhặt, quá mười giờ, epilogue sổ nợ Hồng, màn đen trong nghỉ T347.
- Tuổi mặt từng cảnh (Huyền 16/19/20/22, Quý 19→25), motif không điểm danh, narrator không chốt ý thay khán giả sau khi cảnh đủ chứng cứ, hài chỉ nhắm lễ giáo/đạo đức giả/trưởng giả/Âu hóa. Cảnh dài nhất 10 (~7:09 @150wpm) và 20 cần nghe thật kiểm mệt.
- Asset cũ chưa audit: 99/294 beat needs_inventory_match + 141 adapt_candidate đều chưa chắc tái dùng; inventory audit có thể đẩy thêm beat sang regen/new_gen. Voice cast xung đột Ngoc Ngan/Momo vs ID voices.json và CHA chưa ID — giải quyết ở Scratch trước full batch; không còn rủi ro reuse vì gen mới đủ 348.

## 6. Quy trình và cổng owner (tóm tắt)

Chi tiết từng phase input/output/người làm/cổng/điều kiện qua/rủi ro ở `PRODUCTION-WORKFLOW.md`. Chuỗi: script khóa → production map → inventory asset cũ/reuse audit → storyboard pilot/art lock → voice casting/Scratch → voice full theo hash (gen mới đủ 348/348, không reuse voice cũ) → ElevenLabs P0 test/full → gen hình theo cảnh/anchor/review → animatic/vidkit preview → owner duyệt cắt/nhịp → sound mix/master → phụ đề/chapter/title/thumbnail/description → QC chính sách/loudness/mặt/frame 1fps → final render 1080p → upload private/unlisted kiểm monetization/age restriction → publish/Shorts.

- Muse: storyboard/hình/review/QC độc lập trước khi trình. PC: gen voice/ElevenLabs/render **khi owner giao** và qua Tier C credit. Owner: giữ cổng gu/duyệt cast/art lock/credit/cắt nhịp/publish; **chỉ merge khi owner trực tiếp bảo merge**.
- Quyết định owner cần chốt theo cổng: (1) inventory audit xong chọn mức tái dùng hình; (2) pilot art-lock tuổi/costume/mặt mịn; (3) Scratch chọn cast Ngoc Ngan/Momo vs ID cũ + settings + Tier C cho gen mới đủ 348; (4) nghe P0 mưa/cưới/đèn đỏ; (5) duyệt hình theo cảnh; (6) duyệt preview cắt/nhịp; (7) title/thumbnail reach-safe; (8) upload private kiểm icon monetization/age rồi mới publish. Không tự chốt cast/phong cách mới ở map này.
- Missing đã ghi trong 05b: không thấy `rules/01_EDITORIAL_RULES.md` + `rules/03_STYLE_GUIDE.md` riêng trong AMN-16; blueprint cũ còn giả định 64 cảnh/cuốn vở đã bị script khóa thay thế.
