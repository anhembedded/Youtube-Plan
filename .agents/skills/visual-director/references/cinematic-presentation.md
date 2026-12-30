# Cinematic presentation — chuẩn trình bày điện ảnh toàn cục (niche-agnostic)

> Text-only repo copy (2026-12-25): frame-reference images stay with the project asset bundle/Drive and are described inline; no image files are committed here. Rules below are canonical.

Đây là **nguồn canonical duy nhất** cho hệ dựng điện ảnh của video truyện minh họa (niche-agnostic). Skill khác chỉ trỏ về đây, không copy rule thành bản thứ hai. Frame refer của từng ngách nằm tại `Docs/Niches/<niche>/Channel/visual-references/README.md` — cấm sao chép máy móc pose/màu/vật của tập này sang truyện/ngách khác; chỉ lấy nguyên lý ánh sáng, khoảng cách, chất liệu, camera và typography.


## 1. Presentation mặc định

- **Full-bleed cinematic là mặc định** cho truyện minh họa. Bỏ UI giấy kem, panel truyện tranh lệch/xiên, viền panel, thẻ chương giấy, quote plate làm mặc định; chỉ dùng khi owner/blueprint chọn rõ treatment comic-page cho video đó.
- Tranh dùng toàn khung đúng tỉ lệ; **không chừa/pad/nén/bóp méo tranh để tạo dải phụ đề** — phụ đề là overlay hậu kỳ.
- Letterbox mềm, vignette nhẹ, grade theo địa điểm **gần trung tính** (`amber-teal` mặc định; `warm-home`, `redlight-teal`, `rain-teal`, `wedding-amber`, `wedding-night`, `dawn` khi địa điểm/thời điểm đổi thật; lift đen nhẹ, đen không bệt, da không ám cam, saturation/brightness khóa trong lớp grade), grain cực nhẹ **trần 0.015** (mặc định ~0.01).
- Cấm sharpen / clarity / local-contrast / saturation-contrast stack lên toàn khung: chúng phóng impasto nguồn thành mặt sần đắp vữa. Renderer không được đắp texture lên da.
- Typography: serif mảnh, lower-third trên vùng tối, không che mặt/mắt/tay vật chứng; title mở phim + thẻ chương + chữ ending là đủ. Chữ không lặp phụ đề, không spoil payoff.

Refer: hook full-bleed — nhân vật trong không gian, tiền cảnh cửa/hoa, đèn đỏ hậu cảnh; chapter typography — chữ lower-third vùng tối, mặt không bị che; DO/DON'T giấy kem vs điện ảnh.

## 2. Mỹ thuật nguồn (gen hình)

- Sơn dầu lãng mạn: **mặt và tay mịn, sáng, matte tự nhiên**; impasto chỉ ở vải, rèm, gỗ, tường, mưa, nền. Không glossy/doll, không beauty-filter nhựa, không anime/airbrush.
- Mặt/tay sần, crusty, đắp vữa = lỗi **tấm nguồn**: gen lại tấm nguồn, không vá bằng renderer, grain, blur hay beauty filter. Gen lại đính đủ 3 refer: (1) ảnh gốc của khung, (2) anchor đúng nhân vật trong khung, (3) style refer mặt mịn đã duyệt. Giữ composition, identity, tuổi, trang phục ngữ cảnh, hành động, ánh sáng, job điện ảnh; chỉ sửa da. Ảnh nhiễm lỗi nặng thì gen mới từ packet, không chỉnh đi chỉnh lại.
- Identity/age/beauty hierarchy khóa trong anchor hệ của **từng ngách** (`Docs/Niches/<niche>/rules/` & `Channel/characters/`): nhân vật chính đúng tuổi cảnh, giữ đặc điểm nhận diện mọi giai đoạn; nhân vật phụ đúng tuổi, không lấn tuyến nhân vật chính. Không hardcode tên hay tạo hình nhân vật của một truyện cụ thể vào quy chuẩn toàn cục.
- Trang phục theo **ngữ cảnh** thắng giai đoạn: ở nhà khác ra phố/tiếp khách/lễ/sân khấu; giàu nghèo đúng hoàn cảnh cảnh, không để nhân vật nghèo trông đại gia hay ngược lại.
- Đạo diễn cảnh, không minh họa thoại: supplement / counterpoint / withhold; test tắt tiếng vẫn đọc được quan hệ và quyền lực. Cấm pose album cưới/catalog, xếp hàng cười trực diện, trực diện khóc, minh họa literal danh từ trong câu thoại. Dùng qua vai, profile/lưng, phản chiếu gương, bóng ngược sáng, tiền cảnh mờ, hậu cảnh sâu, khoảng trống âm, nhân vật nhỏ trong khung.
- Master sạch: không text/chữ/số/bong bóng/UI/watermark trong tranh.

Refer: mặt mịn SC08; DO/DON'T mặt sần vs mặt mịn — trên là DON'T (noise + contrast + crop cận phóng impasto), dưới là DO; nguồn đúng tuổi IMG-223 — trẻ đầu 20, buồn mà không già/tiều tụy, impasto ở gỗ/vải/nền; cưới chiều sâu — tiền cảnh ly/hoa mờ, nhân vật chính nhỏ giữa tiệc, không pose album.

### Prompt gen — thứ tự bắt buộc

1. Style refer mặt mịn đã duyệt (đính ảnh thật, không chỉ viết chữ "oil painting").
2. Anchor identity từng nhân vật trong khung (đính ảnh thật).
3. Anchor state/trang phục + location/prop nếu có.
4. Scene Visual Packet: tuổi, quan hệ/quyền lực, thời điểm, thời tiết, nguồn sáng, hành động, **7 trụ ngôn ngữ điện ảnh (`§2.1` bên dưới)**, vật chứng.
5. Negative locks: no crusty/rough impasto skin, no glossy doll face, no beauty filter, no text/UI/watermark, no wedding-album pose, no flat theatrical stage blocking, no dollhouse cutaway, đúng các khóa identity của hệ (vd không ria/kính nếu anchor khóa vậy).

### 2.1 Ngôn ngữ điện ảnh từng frame vs. Anti-Stage Gate (owner chốt 2026-12-28)

Tách rõ **chuyển động máy hậu kỳ của Vidkit** (`establishing-push`, `profile-drift`, `quiet-hold`...) khỏi **vị trí máy quay trong tranh** (`OTS`, `góc thấp/cao`, `qua khe cửa`, `phản chiếu`). Không có 7 trụ này thì generator mặc định dàn **sân khấu phẳng** (ngang tầm mắt vuông góc tường, xếp hàng ngang trục X, sáng đều — xem bảng đối chiếu tại `Channel/visual-references/README.md` của ngách đang chạy):

- **`LOCKED` trên từng frame `MASTER_KF` & `NEW_IMG` / `EDIT_FROM_KF`:**
  1. **Ý đồ / Subtext (1 câu):** khung kể thêm điều gì *ngoài* thoại (quyền lực, giấu giếm, chia cắt, mất mát).
  2. **Góc máy & Điểm nhìn (`Angle / POV`):** cấm mặc định *ngang tầm mắt vuông góc tường*. Ghi rõ `OTS` (qua vai), `low`, `high`, `sau lưng`, `qua khe cửa/cửa sổ`, `qua mặt kính phản chiếu`, hoặc `từ trong nhìn ra`.
  3. **Chiều sâu trục Z & Tiền cảnh che (`FG / MG / BG + Occlusion`):** ít nhất 3 lớp chiều sâu; tiền cảnh che nhẹ 1 phần khung (vai, mép cửa, cột, song gỗ, tủ kính) đẩy mắt vào trung/hậu cảnh.
  4. **Đường dẫn mắt (`Eye Path`):** thứ tự nhìn `A → B → C` rõ ràng.
  5. **Khung trong khung / Vật chia cắt (`Framing Device`):** cột, ngưỡng cửa, khung kính, bóng tối — **cấm viết** `"A bên trái, B bên phải, C ở giữa"` trần trụi không kèm trục Z và vật chắn.
  6. **Tương phản sáng–tối có nghĩa (`Light Split`):** nguồn sáng thật chia phe (ngược sáng vs tối, ấm vs lạnh); cấm sáng phẳng đều cả dàn diễn viên.
  7. **Eyeline / Giấu mặt (`Withhold & Negative Space`):** ai nhìn ai, ai quay đi, mặt ai được giấu trong bóng/sau lưng/phản chiếu.
- **`OPEN` (chống bó cứng — để AI vẽ sống):** cử chỉ tay/nếp vải phụ tự nhiên (`secondary hand/fabric folds`), đồ lặt vặt nền, hoa văn gạch/cây/rèm, `mm` ống kính chính xác, chất cọ impasto trên nền/gỗ/vải.
- **Anti-Stage Gate (FAIL phải sửa brief/gen lại):** xếp hàng ngang `≥ 3` người cùng mặt phẳng trục X · cắt đôi nhà kiểu hộp búp bê sân khấu (*cutaway*) · sáng đều phẳng mất chia phe · thiếu đồng thời góc máy POV + tiền cảnh che + chiều sâu Z *(trừ cảnh `quiet-hold`/đối xứng có chủ ý ghi rõ lý do)*.

## 3. Camera, tiền cảnh, chuyển cảnh

Camera theo **job kịch tính**, ghi trong storyboard/timeline từng beat:

| Job | Camera | Dùng khi |
|---|---|---|
| establishing-push | toàn cảnh push-in chậm 2–4s mở cảnh | đổi địa điểm/thời gian |
| profile-drift / pan | trôi ngang rất nhẹ theo profile/gaze | đối thoại, nghe, chờ |
| macro-push | cận vật chứng/tay/nhẫn/thư/sổ | vật chứng đổi nghĩa cảnh |
| pull-back | lùi ra cuối cảnh | cô độc, hệ quả, khoảng trống |
| memory-pull | lùi + mềm sáng | ký ức, echo quá khứ |
| quiet-hold | zoom vi mô, gần như tĩnh | vùng lặng/bi kịch |
| ending-hold | giữ chân dung, focal mắt | epilogue/credits |

- Trần zoom: **mặt/cảnh thường 1.06**, quiet-hold 1.04, ending 1.05, **macro vật chứng 1.12**. Pan trần ±0.03 (quiet ±0.02). Không crop/zoom cận mặt vượt độ phân giải nguồn — đó là cách phóng impasto thành đắp vữa. Focal neo mắt hoặc vật chứng, không neo tâm hình mù.
- Tiền cảnh mờ theo địa điểm: bokeh đèn ấm cảnh đêm, bokeh nến lễ cưới, mưa cảnh mưa, bụi nắng ban ngày; flicker đèn/nến chỉ cảnh đêm có nguồn sáng thật. Tiền cảnh không che mắt, không thành vệt tròn lộ liễu.
- **Vùng lặng** (bi kịch/đỉnh đau, blueprint đánh dấu): quiet-hold, không tiền cảnh phô diễn, không flicker, không đùa hình/tiếng. Cảm xúc kể bằng vật chứng, khoảng cách, ghế trống, cửa khép, bóng, tay, im lặng.
- Transition: dissolve ~0.35s trong cảnh, ~0.55s sang cảnh, fade-black ~0.7s vào chương lớn/vùng lặng/ending. Không cắt cứng giật ở cảnh trữ tình; không dissolve mọi beat thành slide.

Refer: đèn đỏ quiet-hold — qua vai, sổ vật chứng, đèn đỏ điểm, mặt giữ phẩm giá; profile memory; ending portrait + typography, ending áo trắng — chân dung căn đường mắt, chữ vùng tối, không slide gallery.

## 4. Build: vidkit native, không Python dựng chính

- Build bằng **vidkit native** lớp `cinematic-fullbleed` + `title-typography`/`chapter-typography`, transition dissolve/fade-black, mixer sidechain-duck. Không dựng video chính bằng script Python/PIL/ffmpeg rời; script rời chỉ là legacy/thử nghiệm, không phải đường giao hàng. Thiếu khả năng trong vidkit thì sửa vidkit (`vidkit-dev`) kèm test, không né bằng renderer ngoài.
- Tận dụng **full preview** của vidkit để duyệt toàn phim, không chỉ segment, trước final.
- Lệnh chuẩn (từ `tools/vidkit`, đường dẫn project thật của video):

```bash
python -m vidkit video-doctor
python -m vidkit video-check <project>
python -m vidkit video-make <project> --quality preview --workers 2
python -m vidkit video-make <project> --quality final --workers 1   # 1920x1080@30
```

- Asset: đăng ký register + manifest trước khi timeline dùng; ảnh nhị phân ở Drive thư mục riêng của dự án kèm mã thư mục/file; thay ảnh **giữ đúng tên file**, update Drive tại chỗ + manifest md5/size + checklist, không sửa timeline. Máy render pull bản mới nhất và **tải lại asset đã thay**, không dùng asset cũ trên máy local. BGM/asset copy thật vào thư mục project, không symlink ra ngoài nếu checker chặn.

## 5. Audio: voice ngang nhau, BGM nổi mà không át lời

- Đo loudness từng clip/vai trước khi mix. **Voice diễn viên chuẩn hóa ngang voice dẫn chuyện**: lấy median LUFS của người dẫn làm mốc, offset từng vai về mốc, giữ ~50% chênh lệch từng clip để không giết thì thầm/tiếng hét, trần true-peak an toàn. Báo bảng LUFS từng vai trước–sau.
- **BGM to hơn mức nền mờ**: rõ cảm xúc ở khoảng lặng/ending, nhưng **sidechain-duck dưới thoại** để lời luôn rõ; ghi `below_voice_db` và mức duck đo thật. Vùng lặng giữ tiết chế theo blueprint (có thể rút BGM hẳn), ending cho BGM nổi.
- Full mix đo integrated LUFS + true peak + LRA, báo số thật; nghe kiểm 1× thoại nhân vật phụ nhỏ tiếng nhất và điểm nối ending bằng tai người trước final.


- **Trải nghiệm nghe–nhìn là cổng cứng (owner chốt 2026-12-24):** nguồn âm nhìn thấy trên hình phải nghe thấy, hoặc ghi rõ lý do withhold trong ma trận AV từng cảnh (địa điểm/thời tiết/sự kiện/hành động vật chứng × ambience/Foley/diegetic/score/voice; ô trống mặc định là lỗi). Mưa trên hình = nghe mưa mái/cửa sổ/phố ướt đúng khung; cưới/lễ/quán/phố đèn đỏ = nhạc diegetic + không khí đám đông/phòng, nghe qua không gian/muffled qua rèm-tường-cửa; tàu điện/cửa/tách/giấy/guốc/ghế/nhẫn/sổ cận cảnh = Foley tương ứng. Rule chống minh họa thoại chỉ cấm tiếng lặp lại câu nói hoặc lộ điều hình giấu, không cấm tiếng của thế giới đang hiện diện — bản 06b cũ cấm tiếng mưa ở cảnh mưa và tiếng cưới ở đám cưới là lỗi đã sửa, không tái áp.
- **Ambience bed chạy qua cut:** một bed cho mỗi địa điểm/thời tiết, liên tục qua ranh cảnh cùng không gian, J-cut vào trước hình 1,0–1,5s, L-cut đuôi 1,0–1,5s, fade ~1,4s. Cấm ambience chỉ establishing 2–4s rồi biến mất. Vùng lặng vẫn giữ room tone hiệu dụng −42…−46 LUFS; im tuyệt đối chỉ khi blueprint ghi rõ.
- **Mức hiệu dụng đo thật:** ambience −36…−40 LUFS (mưa/đám đông/phố −34…−36), Foley đỉnh −28…−32, nhạc diegetic −32…−36, score duck dưới thoại và lùi thêm 2–3dB ở cảnh mưa/cưới. Gain đặt theo công thức `gain_db = LUFS hiệu dụng mục tiêu − LUFS file đo thật`; lớp nào thấp hơn voice quá 40dB coi như không tồn tại (lỗi cũ: file −35…−56 LUFS đặt gain −30/−25 thành −65…−85, không nghe được). BGM blanket không tính là phủ ambience/diegetic; ambience sai địa điểm (thì thầm sân trường ở đám cưới) là lỗi dù nhỏ tiếng.
- **Reconcile + test nghe:** 06b cue → timeline clip → asset tồn tại đúng địa điểm → nghe đoạn mẫu mưa/lễ/phố/vùng lặng/ending. Test tắt hình: nhắm mắt biết đang ở đâu, trời gì, sự kiện gì. Test tắt tiếng nhìn: nguồn âm trong khung có tiếng tương ứng hoặc lý do withhold. Thiếu asset thì viết spec gen ElevenLabs (mã/file, prompt nguyên văn khóa thời đại, avoid, duration, loop/one-shot, stereo, LUFS mục tiêu, cue placement, register/manifest, QC nghe) bàn giao người gen, báo gap cho owner, không tự nhận đủ. Chi tiết cổng: `audio-director` §2.

## 6. QC và cổng duyệt

Review độc lập trước owner, theo thứ tự:

1. **Frame QC**: trích frame 1fps/contact sheet toàn phim; blank/paper-only = 0; frame đầu và frame chuyển cảnh có hình thật; typography không che mặt, đọc được cỡ điện thoại.
2. **Mặt/identity QC**: soi crop mặt cận–trung toàn bộ hình lên hình; flag sần/đắp vữa, sai tuổi, sai identity, phụ đẹp cạnh chính, trang phục sai ngữ cảnh. Flag là gen lại nguồn theo §2, review before/after từng tấm.
3. **Camera QC**: zoom/pan không vượt trần, focal đúng mắt/vật chứng, tiền cảnh không che mắt/lộ vệt, vùng lặng không phô diễn, không beat tĩnh chết quá lâu ngoài chủ ý.
4. **Audio QC**: bảng LUFS vai trước–sau, BGM duck đo thật, full mix LUFS/true peak, phụ đề khớp cue, không phụ đề đôi; **ma trận AV từng cảnh đủ 4 lớp, mưa nghe mưa, cưới/lễ có nhạc diegetic, địa điểm mới có room tone, vật chứng cận có Foley, vùng lặng còn room tone, test tắt hình/tắt tiếng đạt** — thiếu một là REVISE, BGM blanket không che được.
5. **Asset QC**: timeline reference missing = 0 khi asset đã assemble; register/manifest/Drive khớp md5/size.

**Cổng merge:** chỉ push/merge khi owner **trực tiếp nói merge**. Duyệt nội dung/hình/gu, bảo "làm tiếp", "chốt" không tự suy thành phép merge. Chưa có lệnh merge thì giao bản local + sheet/preview và dừng.

## 7. Lỗi thường gặp

| Lỗi | Nguyên nhân | Sửa đúng |
|---|---|---|
| Mặt sần đắp vữa | impasto nguồn + grain/contrast/sharpen + crop cận | gen lại nguồn mặt mịn; grain ≤0.015; bỏ sharpen/clarity; zoom mặt ≤1.06 |
| Mặt nhựa/doll | beauty filter, da quá sáng láng | gen lại matte sơn dầu, giữ cấu trúc mặt/tuổi |
| Nhân vật già hơn cảnh | sửa quá tay "đời/tiều tụy" | gen mới từ anchor đúng giai đoạn, không chỉnh tiếp bản sai |
| Phụ đẹp cạnh chính | anchor phụ tài tử/xinh | anchor plain đúng tuổi, ánh sáng ưu tiên nhân vật chính |
| Pose album cưới | prompt chỉ liệt kê người/đồ | packet ghi gaze, khoảng cách, tiền cảnh, negative space, job điện ảnh |
| BGM át thoại / voice phụ nhỏ | gain theo cảm tính | đo LUFS từng vai, chuẩn hóa median, sidechain duck, báo số |
| Mưa không tiếng mưa, cưới không nhạc | rule chống minh họa áp quá tay + ambience establishing rồi tắt + gain SFX chìm −65…−85 LUFS + stock pending không reconcile | ma trận AV từng cảnh, ambience bed qua cut J/L, diegetic đúng sự kiện, gain theo LUFS đo thật, test tắt hình/tắt tiếng (`audio-director` §2) |
| Render ra hình cũ | máy render dùng asset local cũ | pull mới + tải lại asset thay theo manifest, verify md5 |

## 8. Timeline realization audit — storyboard hay chưa đủ, adapter phải giữ grammar (owner-locked 2026-12-25)

Lỗi từng gặp trên bản preview dài: storyboard có camera job từng beat, nhưng adapter timeline hardcode mọi sub-beat `establishing-push` + zoom-in + pan phải; review ảnh 1fps và validator continuity đều pass nên lỗi lọt tới lúc sắp render 71 phút. Từ nay **không build/trình bất kỳ preview nào (mọi độ dài, kể cả một cảnh/animatic) hoặc final khi chưa audit timeline đã sinh ra theo từng beat** đối chiếu `06` + `subframes/` (job, hướng zoom, trần zoom, focal neo mắt/vật chứng, pan/eyeline, continuity cùng tranh, nhịp gộp hero), không chỉ audit storyboard/JSON nguồn. Render xong phải qua `video-qa` độc lập; **QA PASS mới trình owner**, còn P0/P1 chưa sửa thì không trình (owner-locked 2026-12-30).

### 8.1 Camera phải sống sót qua adapter

- Adapter/builder phải map từng segment/sub-beat từ `visual_job`, `camera_transition_plan`, scene, shot size, focal và loại crop sang camera thật. Cấm hardcode một move/zoom/pan cho mọi clip, cấm suy move chỉ từ crop A/B/master.
- `macro-push` chỉ cho vật chứng/tay/nhẫn/thư/sổ/giày/đạo cụ đổi nghĩa; crop mặt/hai người là profile-drift/quiet-hold/establishing tùy job, zoom mặt vẫn trần 1.06. Macro chiếm khoảng **4–7% thời lượng** là vùng khỏe; trên 10% phải có bằng chứng semantic từng clip, không lấy crop-inset làm macro hàng loạt.
- Phân bổ tham chiếu, không quota máy móc: establishing/push 35–50% thời lượng, profile-drift/pan 20–35%, quiet-hold 10–20%, pull-back/memory-pull 5–12%, macro-evidence 4–7%, ending/static phần còn lại. Ngoài vùng này phải giải thích bằng kịch bản; một move trên 60% thời lượng hoặc push-in trên 90% clip là **REVISE** trừ treatment tĩnh có chủ đích được owner duyệt.
- Pan hướng theo eyeline/focal/bố cục/chuyển động trong tranh; báo pan trái/phải/0 và pan_y. Một chiều pan chiếm trên 75% clip pan là dấu hiệu hardcode, phải audit. Pan_y chỉ chọn lọc cầu thang/ngước/cúi/bình minh/vật chứng dọc, không rải mọi clip.
- Một master một chuyển động một hướng; refresh 3–5s bằng cut/inset/phản ứng/vật chứng/focal shift. Cấm đảo zoom/pan cùng tranh, cấm nhảy scale/focal ở biên cùng asset; clip kề cùng picture phải nối khớp scale/focal/vận tốc hoặc cut crop có chủ đích rõ.
- Motion audit bắt buộc trước preview dài: số clip và % thời lượng từng move, push/pull/static, pan trái/phải/y, zoom delta theo move, reversal cùng tranh = 0, boundary jump, clip dài nhất, median refresh. Validator continuity pass không thay motion audit.

### 8.2 Depth 2.5D, particle, light, flicker phải có nguồn và liều lượng

- Depth layer là **hero-shot grammar**, không mặc định toàn phim. Báo rõ số hero clip, tổng giây, beat nào, parallax/scale/blur/anchor; layer chưa QC mask/ghost/halo thì không mở rộng hàng loạt. Nói “2.5D” phải kèm phạm vi thật, ví dụ 8 hero/72s, không để owner hiểu toàn phim có depth.
- Particle/light/flicker theo **nguồn sáng nhìn thấy**: đèn dầu/nến/đèn lồng/đèn đỏ mới candle/warm/red/flicker; nắng/sân trường/cửa sổ mới sun-dust; mưa không hạt mưa procedural, dùng glow đèn + bề mặt ướt + tiếng mưa. Cảnh ban ngày/bếp/trường/bi kịch không nguồn đèn phải `none` hoặc dust rất nhẹ. Particle trên 90% clip, light/flicker rải mọi cảnh, hoặc foreground không đổi theo địa điểm là **REVISE** trừ proof frame cho thấy restraint và nguồn sáng rõ.
- Hiệu ứng sáng phải qua **visibility proof sau encode ở cỡ owner xem**: frame ON/OFF hoặc contact mẫu hook/mưa/cưới/dawn/đèn đỏ/cảnh thường. Thấy được nhưng không tuyết, không phủ mặt/tay/vật chứng, không lấn bi kịch. Khai particle trong JSON mà frame không thấy = chưa làm; thấy như tuyết/phủ mặt = làm quá tay.
- Exclude mặt/tay/vật chứng cho particle mạnh/hero/cận; cảnh thường giảm count/radius/strength trước khi thêm exclude tốn hiệu năng.

### 8.3 Audio cinematic phải phủ cảnh, không chỉ có asset

- Ma trận AV từng cảnh đối chiếu timeline thật: ambience bed, Foley vật chứng/hành động, diegetic music, score/voice. Asset có trong register nhưng không có cue đúng cảnh coi như chưa dùng.
- Foley one-shot phải phủ hành động cận/đổi nghĩa: cửa/then, giấy/thư, nhẫn, guốc/giày, vải, ô tô, sổ/tiền/cân, tiệm may/vàng, hành lang, quạt/sổ, gió/lá khi hình/thoại gọi tên. Báo số cue Foley, asset nào chưa dùng và vì sao; vài cue rải 71 phút không tự gọi là phủ Foley.
- Bed/music/Foley không stack che thoại. Voice-forward đo dialogue-gated/short-term LUFS, mức BGM/SFX dưới thoại, phone-mono, integrated/LRA/true peak sau preview. Pilot excerpt pass không thay dialogue QC toàn phim.

### 8.4 Proof và checklist trước mọi preview/final

Trước mọi preview (mọi độ dài) hoặc final, phải có:

1. **Review ảnh 1fps/contact sheet** toàn phim: asset/thoại/bối cảnh/người nói/trang phục/vật chứng, đen khung, ghost/halo, typography, ending. Ảnh tĩnh không duyệt camera.
2. **Motion proof 45–60s** ở profile preview thật, gồm establishing-push, profile-drift, pull-back/memory, quiet-hold, macro-evidence, hero depth, ending-hold và transition đại diện. Soi chuyển động thật: không giật tới-lui, không nhảy biên, không zoom mặt quá tay, depth không ghost/halo, particle không tuyết.
3. **Motion audit số liệu** theo §8.1 và distribution particle/light/flicker/depth theo §8.2.
4. **Audio audit** theo §8.3: bed/music/Foley cue count, asset chưa dùng, gain/below-voice, dialogue QC sau render.
5. **`CINEMATIC-CHECKLIST.md`** trong thư mục build: đã làm / chưa làm / không làm có chủ đích, kèm số liệu timeline thật và minor còn treo. Cấm tuyên bố “cinematic/cinematic+ hoàn chỉnh” khi camera distribution, motion proof, particle restraint, Foley coverage hoặc dialogue QC chưa qua.

### 8.5 Đường review/render vidkit không được đốt thời gian sai tầng

- Review ảnh 1fps dùng đường **images-only/lazy-audio**: `video-frame` mặc định không mix audio; draft/image review dùng `--no-audio`/`--images-only` khi build. Chỉ bật `--with-audio` khi cần audio-reactive/info. Nếu review ảnh spawn FFmpeg mix voice toàn phim là bug/workaround sai, dừng và sửa đường đi.
- Contact sheet phải streaming/giới hạn frame mỗi sheet, ghi từng sheet; cấm nạp mọi frame vào RAM. Scene/composition build lâu phải báo riêng phase timing và dùng cache khi vidkit có.
- Preview/final mix audio một lần; sửa hình/camera/particle mà audio cues không đổi phải tái dùng audio mix cache/stem khi vidkit hỗ trợ, báo cache hit/miss. Đổi gain/cue/timing/loudness mới invalidate.
- Profile render phải verify kích thước/fps/preset/CRF thật ở output, không tin tên profile. Ví dụ preview480p10 phải ra đúng 854×480@10; ra 852×480 hoặc preset/CRF không nối là bug cần ghi, dùng đường quality đã verify.
