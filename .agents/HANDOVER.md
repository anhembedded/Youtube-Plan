# Bàn giao AMN-16 Làm Đĩ short · 2026-12-22

**Việc đang dở:** gen 10 câu giọng cho đoạn 35 giây rồi dựng lại `VP-098` theo giọng mới.

## Resume
- **Đã kiểm:** `VP-098` dựng được bằng `video-make` (35,5 s, 1920×1080); `check_docs.py` OK; mọi thứ đã trên `main`.
- **Chưa làm:** chưa gen giọng nào, chưa tốn credit; chưa nghe, chưa review độc lập.
- **ElevenLabs:** plugin `elevenlabs@elevenlabs` đã cài cho Claude Code và Codex trên máy này; Claude Code đã đăng nhập (2026-12-22). Phiên mở trước đó phải `/reload-plugins` hoặc mở phiên mới.
- **Bước tiếp:** gen theo [05b](../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/short/vi/05b_VOICE_PRODUCTION.md), lưu đúng tên vào `short/vi/voice/`.

## Giọng owner đã chọn (2026-12-22)
- Người dẫn: `Dam - Narrator` (8 câu).
- Huyền: `Trinh - Warm, Friendly, Southern Female` (`T07`). Giọng miền Nam, trong khi Huyền là gái Hà Nội.
- Mẹ Huyền: `Huong - Calm, Soft, Friendly` (`T09`).
- Model `eleven_v4`, `stability` 0.42, `similarity_boost` 0.78, mỗi câu một tệp.

## Khi có giọng, dựng lại VP-098
- Dự án: [timeline.json](../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/produce/VP-098_vi/timeline.json), [sổ tài sản](../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/asset-register.md).
- Lệnh: `PYTHONPATH=tools/vidkit python -m vidkit video-make <thư mục VP-098_vi>` (lệnh `./vidkit` không chạy trên máy này vì không có `python3`).
- Sổ tài sản nằm ở `long/vi/`; tệp ngoài thư mục đó bị từ chối. Chép take mới vào `long/vi/voice/`, tên bắt đầu bằng mã `VO-nn`, thêm dòng vào sổ.
- Đổi giọng là đổi thời lượng: clip `voice` tự nối (`after`), nhưng 10 clip `video` (`S01`–`S10`, mỗi cảnh một câu) và các clip `ui..` (`Snn-Lxx`) ghi giây tuyệt đối. Phải dời mốc từng cảnh theo câu của nó.
- Đường tiếng cũ trộn sẵn giọng và nhạc; bản mới cần một clip `bgm` riêng (kho `Docs/Resources/Audio/BGM/`).
- Đừng dùng `group` hay `transition` trong timeline này: đã thử, mỗi cảnh mờ từ đen lên.
- `build-manifest.json` để trong `build/` (không commit) vì bản này chưa để đăng và chưa có Publish-Pack.

## Còn mở
- Bản dọc 9:16 chưa dàn. Ảnh `canh-doc-*.webp` cháy chữ “Vùng phụ đề”.
- Kịch bản dài [Rev 2](../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/05_SCRIPT.md) (242 câu) chờ owner duyệt; chưa chạy lượt nghiên cứu meme.
- [D-244](../Docs/Decisions/D-244_amn16-consolidation-newest-rule-wins.md): Git của AMN-16 trái `CLAUDE.md`, TikTok trái D-046, bảng đổi tên cổng chưa được owner xác nhận.
- Repo đang công khai; thư mục Drive nguồn đang cho ai có link cũng sửa được.
- Worktree `Youtube-Plan-amn16-clean` đã gộp hết, xóa được khi owner muốn.
- Nhánh cục bộ `codex/*`, `wip/amn13`, `claude/epic-52-*` còn commit chưa gộp; thuộc việc khác, không đụng.

---

# Bàn giao AMN-16 Ali Baba Short · 2026-12-17

- [Bản duyệt Rev 3 có 14 tranh mới và mix Rev 2](../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/ali-baba-forty-thieves-2026/short/vi/preview/rev3/Rev3-art-review-80s.mp4) dài 80,70 s. [Resume AMN-16](../Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/HANDOVER.md#resume) giữ bước nghiệm thu.
- Chờ duyệt ảnh có tiếng và kiểm độ nét Full HD. Bản xuất Rev 2 trên main giữ làm mốc đối chiếu.

---

# Bàn giao AMN-15 Pilot 01 long/en · 2026-12-14 · v2.41

- Bản duyệt hiện hành `C:/Users/hoang/Videos/AMN-15/Pilot01-v235/qg7-audio-revision/pilot01-v241-1080p-review.mp4`. Video 1080p30, 13:03,5, 23.505 frame, 7 chapter. [Hash và QC](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/qg7-audio-revision/v241-review-evidence.json).
- v2.39 thay mix S04 và đường phố → gallery, ghép ORI-06 Jessica, giữ hơn 22 s sau thoại. v2.40 đồng bộ hai ô trích Note 01/02. v2.41 sửa hai frame chớp café ở mỗi lượt, giữ AAC và mốc chương. [Recipe, scan nguồn và ảnh](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/qg7-audio-revision/README.md#bản-duyệt-v241--2026-12-14).
- [Gói đăng nháp v2.41](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/publish/Publish-Pack.md) và [PDF Notebook nhẹ](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/booklet/Corner-Notebook-Weekend-Plans.pdf) đã có. URL Notebook công khai còn thiếu. Hồ sơ QG-7 tiếp tục REVISE, chưa có HG-1 bảy chương, HG-2 hay HG-3. Giữ bản v2.35 người dùng đã chốt. Loại bỏ suy diễn PASS từ scan hoặc ASR.
- [Tiếp nối đúng lỗi và mốc](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/07_REVIEW_REPORT.md). Nghe các cue còn bất nhất, rà đủ provenance của mix thừa kế, hoàn thiện shot log, rồi trình nghiệm thu điện thoại và đúng file.

- Rà lại v2.41 đã chạy 162 shot và QG-7 độc lập. [Hồ sơ cue và mix](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/qg7-audio-revision/v241-audio-and-craft-audit.md) thay cho nhắc làm bảng shot. Hai cue và ba vùng mix còn cần kiểm theo báo cáo. Gói WAV đối chiếu cục bộ `v241-audio-cue-review.zip`.
- [Nhận diện The Corner Stories](../Docs/Niches/AMN-15_English-Learning-System/Channel/Identity-and-Profile.md) và [cài đặt YouTube](../Docs/Niches/AMN-15_English-Learning-System/Channel/Platform-Settings.md) nằm trong repo theo mẫu AMN-13. Ảnh nằm ở `Channel/Art/`. Handle chưa xác nhận trên Studio.

---

# Bàn giao mới nhất · AMN-15 Pilot 01 long/en (2026-12-14)

**Pull `main` trước.** Chạy `git pull --ff-only origin main`, đọc ghi chú dưới đây rồi tiếp tục REVISE cho Pilot 01. Owner nói “cần gen gì thì gen đi. hỏi tui làm gì” và đã giao phần chuẩn bị kỹ thuật, audio và gói đăng. QG-7 vẫn REVISE. HG-2, HG-3 và quyết định đăng công khai vẫn chưa ghi nhận.

- **File thử cần mở:** `C:/Users/hoang/Videos/AMN-15/Pilot01-v235/qg7-audio-revision/pilot01-v238b-audio-proof.mp4`. SHA-256 `680b90db82b86b9dd508b07a03a2d4dc20e6d63b25bc5f6ccb2ec0a04fdb859c`. Bản v2.38b dài 12:55,5, 1080p30, 23.265 frame và bảy chapter. Đã giải mã toàn tập và xác nhận hash luồng hình trùng v2.37. File MP4 nằm ngoài Git, nên khi đổi máy cần dùng cùng file và kiểm SHA. Bản đối chiếu v2.37 ở `C:/Users/hoang/Videos/AMN-15/Pilot01-v235/delivery/pilot01-v237-1080p-review.mp4`.
- **Âm thanh đã xử lý thử:** Thay nền phố → gallery bằng BGM-01 và VA-321 có nguồn; thử thay Kitchen To Sofa (VA-763) bằng hiệu hai mix của cùng timeline. Bản v2.38 đầu lệch canh, dùng **v2.38b** đã canh theo mẫu PCM. Bảy cửa sổ kiểm mỗi lượt cho thấy tín hiệu cue cũ giảm khoảng 95%. Còn phần dư cần xác minh; ưu tiên xuất mix sạch từ các lớp đã rõ nguồn nếu cần. Kiểm nghe hai đầu đoạn ở cả Comic và Replay cùng thoại kề cảnh. [Hồ sơ và số đo](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/qg7-audio-revision/README.md).
- **Jessica đã có:** [Take ORI-06](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/qg7-audio-revision/ORI-06_jessica_candidate.mp3), Eleven v4, 7,36 s. Clip thử `takeaways-jessica-preview.mp4` nằm cùng thư mục MP4. Take chưa ghép vào v2.38b. Khi tích hợp, giữ 22 s đọc Summary sau lời dẫn theo [05b](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/05b_VOICE_PRODUCTION.md); đối chiếu mốc và đoạn chào cũ trước khi thay.
- **Hồ sơ phản biện:** [QG-7](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/07_REVIEW_REPORT.md) có trạng thái các lỗi. [Bảng thoại](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/qg7-v237/voice-cue-audit.md) đo 101 vị trí và kiểm đủ năm vị trí take B của Cap. Đây là bằng chứng khớp tín hiệu, còn kiểm lời phát thực tế. [Kiến trúc](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/04_STORY_ARCHITECTURE.md) đã ghi bảy chương; addendum phạm vi mới vẫn cần chốt HG-1 theo hồ sơ. TPL-06 chạm mép trên ở Takeaways còn cần sửa ở bản phát hành.
- **Chuẩn bị publish:** Đã có [copy YouTube nháp](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/publish/YouTube-copy-draft.md) và [ba thumbnail nháp](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/qg7-audio-revision/thumbnail-draft-phone-size.jpg). Còn URL Notebook cho bình luận ghim. [QC cuối](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/08_FINAL_QC.md) đang trỏ một bản MKV cũ; [Publish-Pack](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/publish/Publish-Pack.md) còn mẫu. Cập nhật chúng theo đúng file đã khóa sau QG-7/HG-2. Owner kiểm 1× trên điện thoại và ký HG-3 trước khi quyết định đăng theo [D-204](../Docs/Decisions/D-204_amn15-gate2-pass-sl04-narrow-derisk.md).
- **Việc đầu tiên:** Đọc [Resume EPIC-038B](../Tasks/epics/EPIC-038_derisk-english-learning-system/incomplete/EPIC-038B_pilot01-production-and-timebox.md#resume), tiếp tục kiểm âm v2.38b và ghép ORI-06. Sau đó chạy lại phản biện độc lập theo [review-preproduction](skills/review-preproduction/SKILL.md). Khi thay đổi hồ sơ, chạy `python .github/scripts/status_page.py`, `python .github/scripts/check_docs.py` và ghi nhận đúng trạng thái đã kiểm.


---

# Bàn giao mới nhất · AMN-13 / EP-01 long/en (2026-12-12)

Owner yêu cầu dừng dựng và chuyển phiên. Công việc nằm tại `C:/Users/hoang/.codex/worktrees/amn13-ep01-art-direction/Youtube-Plan`, nhánh `codex/amn13-ep01-art-direction`. Mốc dựng đã commit là `6f054834` (ba nền ImageGen), sau `2d1498eb` (VP-037 và TASK-028) và `f50d8d55` (khung thử tĩnh). Tại lúc bàn giao, `main` ở `dc1f1d43`. Giữ riêng AMN-13 và tránh các file dirty của AMN-15 / EPIC-042.

- **Ưu tiên Owner vừa xác nhận:** Chỉ tách nền **cây M16 ở hàng dưới S06**. Ảnh Owner gửi cuối cho thấy M14 đã nổi trên nền giấy, còn M16 nằm trong dải ảnh chữ nhật có nền xanh và mép của hiện vật bên trên. Dùng đúng hàng thứ ba VA-26 (`y=0.175..0.32`), hướng ngang và credit Joe Loong · CC BY-SA 2.0. Giữ M14 và nhịp hiện của hai lớp. Dùng ảnh đầy đủ cho bộ binh và hai trực thăng.
- **Thử nghiệm có kết quả:** `vidkit video-cutout` dùng rembg. Đã chạy `birefnet-general` trên phần ảnh hiện có trong `plates/material-m16.png`. PNG thử và contact sheet nằm ở `C:/Users/hoang/AppData/Local/Temp/amn13-vp037-redesign-mattes/` với tên `amn13-m16-crop-cutout.png` và `contact-sheet.png`. Vidkit báo matte chạm mép trên và dưới. Kiểm mắt trước khi đưa vào dựng. Nếu cần, tạo lại từ dải VA-26 đã khóa, giữ nguyên chi tiết ảnh nguồn. `timeline.json` dùng lớp `VA-306` / `alloy-S6` từ 29–35 giây trong clip mở. Phiên này chưa gắn matte vào timeline, chưa sửa FX engine và chưa render mới.
- **Redesign FX còn mở:** S05 và S07 gắn nhãn, credit vào khung ảnh; S23 bỏ guide lưới, giữ nhịp hé lộ và giữ VA-07 nguyên khung; S24 đặt bản in VA-07 trong không gian trưng bày; S45 dàn hai ảnh UH-1D / AH-1G theo vai trò và đặt credit trong bố cục. Dùng chung vật liệu giấy, olive và đồng của hướng Historical Editorial Cinema. Tái dùng nền ImageGen và lớp Vidkit có sẵn. Kiểm lại [MANIFEST](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/assets/MANIFEST.md), [BAN-06] và ràng buộc từng VA ở bàn giao bên dưới.
- **Nghiệm thu:** Mở [trang review hiện tại](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/art-direction-review/acceptance.html) và [VP-037](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/art-direction-review/VP-037_motion-study/README.md). Chụp khung bản cũ trước khi thay video. Thêm mục riêng so sánh mẫu Owner, khung trước và khung trích sau render cho các cảnh sửa. TASK-028 đã hoàn tất phạm vi pilot ban đầu. QG-7 và HG-2 vẫn mở theo [TRACKING](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/TRACKING.md). HG-2 còn ba quyết định ở phần 4 bên dưới.

---

# Handover — AMN-13 / `EP-01` (*The Weapons of the Vietnam War Explained*) (2026-12-12)

> **Phiên trước vừa hoàn tất:** Thực thi trọn vẹn **Director Review — Layer 6 Creative Revision (`v2.0`)** cho `EP-01 long/en`, kiểm tự động pass sạch (`0` lỗi), cập nhật `TRACKING.md`, `Docs/README.md`, `Docs/Status.md` và commit lên `main` (`20a1f61c`).

## 1. Bối cảnh Ngách & Vị trí Công việc Hiện tại
- **Ngách:** `AMN-13_Vietnam-War-Vietnamese-Eyes` (*Where They Stood · Vietnam War*).
- **Định hướng chiến lược mới (`D-215`, `2026-12-12`):** *Military History as Entertainment, Discovery and Understanding* — cân bằng 4 trụ cột (*Military Encyclopedia*, *Battle Timeline*, *Military Analysis*, *Memory & Philosophy*) và series thử nghiệm **10 video** tại [`Topic-Pool.md`](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/topic-pool/Topic-Pool.md). Tập `EP-01` (*The Weapons of the Vietnam War Explained*, trụ cột 01) là video ưu tiên số `01`.
- **Thư mục tập:** [`Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/`](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/)
- **Cảnh báo Git / Workspace cực kỳ quan trọng:**
  - Giao hàng dự án: `EP-01` commit thẳng lên `main` (không PR). **Commit mới nhất của EP-01:** `20a1f61c` (`chore(AMN-13 EP-01): execute Layer 6 Creative Revision v2.0 ...`).
  - Trong working tree hiện có **sẵn các file dirty / untracked thuộc `AMN-15` và `EPIC-042`** từ luồng việc khác (`Docs/Niches/AMN-15_English-Learning-System/...`, `Tasks/epics/EPIC-042_...`). **TUYỆT ĐỐI KHÔNG** sửa, xóa hay `git add -A` dính các file đó; luôn `git add` đích danh đường dẫn của `AMN-13` + `Docs/README.md` + `Docs/Status.md`.

## 2. Trạng thái Từng Cổng của `EP-01`

### 2a. Bản dài tiếng Anh (`long/en` — Chủ lực · `8:46` / `526.00 s`)
- **`QG-1` (`🟢 Conditions Satisfied`):** [`01_EDITORIAL_DIRECTION.md`](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/01_EDITORIAL_DIRECTION.md) (`v1.2` — *Observation-led Discovery & Illustrated Curiosity*, đã thỏa hết điều kiện ở `02 v2.0` & `HG-1`).
- **`QG-2` (`🟢 PASS`):** [`02_SOURCE_DOSSIER.md`](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/02_SOURCE_DOSSIER.md) (`v2.0`) & [`assets/MANIFEST.md`](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/assets/MANIFEST.md) (**46 tệp ảnh sạch** trong `assets/images/`).
- **`QG-3 / 🔴 HG-1` (`🟢 PASS · LOCKED`):** [`long/03_DIRECTOR_BLUEPRINT.md`](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/03_DIRECTOR_BLUEPRINT.md) (`v1.3`, Phương án C *Hybrid Illustrated Field Guide*, Title A, Thumbnail chính `Concept A`).
- **`QG-4` (`🟢 PASS`):** [`long/04_STORY_ARCHITECTURE.md`](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/04_STORY_ARCHITECTURE.md) (`v1.3`, `8` phân đoạn `SEQ-00..07`, `23` beat `B01..B23`, đã `reverse-sync` về **`8:46` / `526.00 s`** khớp `06 v2.0`).
- **`QG-5` (`🟢 PASS`):**
  - [`long/en/05_SCRIPT.md`](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/05_SCRIPT.md) (`v1.2`, `1,140` đơn vị lời, `94` câu `T01..T94`) và [`long/en/05b_VOICE_PRODUCTION.md`](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/05b_VOICE_PRODUCTION.md) (`Eleven v4`, giọng *Chuck Miller*, 94 block từng câu theo `D-212`).
  - **Voice thật đã đo kiểm 100%:** Đủ **`94/94` tệp MP3** tại `assets/audio/T01_narrator_b01_01.mp3`..`T94_narrator_b22_04.mp3` (`433.28 s` thoại thô, `8.24 MiB`, `0` lỗi giải mã `ffmpeg`, loudness thô avg `-24.7 LUFS`, peak max `-1.2 dBFS`). **Cấm sửa chữ hoặc `retime` làm méo giọng.**
- **`QG-6` (`🟢 PASS · v2.0 Creative Revision`):**
  - [`long/en/06_VISUAL_STORYBOARD.md`](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/06_VISUAL_STORYBOARD.md) (`v2.0`): `54` shot (`S01..S54`), tổng **`8:46` (`526.00 s`)** sau khi bỏ `67 s` đệm thừa.
  - [`long/en/06b_AUDIO_DESIGN.md`](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/06b_AUDIO_DESIGN.md) (`v2.0`): Phong cách **Historical Adventure & Discovery** tạo tương phản giữa 6 chương; gồm **6 prompt tạo mới đầy đủ tại `§2b`** (`BGM-23..26`, `SFX-51..52`) kèm **100% fallback sẵn trong kho** (`BGM-21a`, `BGM-03/04`, `BGM-19 take2`, `BGM-05`, `SFX-04`, `SFX-48`).
  - **54/54 khung xem trước + HTML duyệt:** `long/en/preview/S01..S54_preview.jpg` & [`06_VISUAL_STORYBOARD_review.html`](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/06_VISUAL_STORYBOARD_review.html).
  - **Đoạn xem thử chuyển động `73.00 s` (`3:24–4:37`, `S23–S30`):** [`long/en/produce/preview/EP01_moving_preview_3m24_4m37.mp4`](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/produce/preview/EP01_moving_preview_3m24_4m37.mp4) (`1280×720`, `24 fps`, `1,752` khung, `~6.75 MiB`, đo bằng `ffmpeg ebur128`: `-14.6 LUFS` / `-1.8 dBFS TP` / `LRA 5.2 LU`), thẻ hồ sơ `S25–S26` rơi xếp lớp động khớp `T46..T49` và thử **Phụ đề Phương án A (*Restrained Documentary*: `#F5F2EA`, không nhảy vàng từng từ)**.
  - **Bản kiểm tự động đã pass (exit `0`):** `check_stock.py` (`33` mã, `0` thiếu), `craft_signals.py` (`CR-05` `none`; chỉ `CR-08` đã giải trình `JUSTIFIED`), `storyboard_html.py --check-previews` (`54/54`), `status_page.py`, `check_docs.py` (`1,764` files).
  - **Script render & bảng A/B phụ đề tham khảo ở scratch phiên trước:** `C:\Users\hoang\.gemini\antigravity\brain\9428c2fe-5c9d-4121-b5b8-9b53d880e2e6\scratch\{render_ep01_previews.py, render_ep01_moving_preview.py, subtitle_AB_test.jpg, contact_sheet_S01_S28.jpg, contact_sheet_S29_S54.jpg}`.

### 2b. Bản ngắn phễu (`short/en` — `D-088`)
- Đã pass tới `QG-5`: [`short/03_DIRECTOR_BLUEPRINT.md`](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/short/03_DIRECTOR_BLUEPRINT.md) (`v1.2`), [`short/04_STORY_ARCHITECTURE.md`](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/short/04_STORY_ARCHITECTURE.md) (`1:08`, `6` beat), [`short/en/05_SCRIPT.md`](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/short/en/05_SCRIPT.md) (`153` từ đọc / `12` câu `T01..T12`, `🟢 QG-5 PASS`) & `short/en/05b_VOICE_PRODUCTION.md`.
- **Chưa làm:** Chưa tạo 12 file TTS `short/en`, chưa chạy Tầng 6–8 cho `short/en`.

## 3. Quyết định Sáng tạo & Ràng buộc Cứng KHÔNG ĐƯỢC PHÁ
1. **3 Trường đoạn Đinh (`06 v2.0`):**
   - **Opening (`S01–S04`, `0:00–0:19`):** Cận thép `VA-08` $\rightarrow$ *match cut* mũi `B-52D` (`VA-40`) $\rightarrow$ tựa `FX-29` nổi gọn trực tiếp trên nền khoang `UH-1` (`VA-39`, crop bỏ súng treo sau tường) cạnh `M14` (`VA-25` phần dưới `y=0.47..1.0`) & `AK-47` (`VA-27`), **không biến thành bìa sách nặng chữ**.
   - **`K-50M` (`S23–S29`, `3:24–4:28`):** *Silhouette axis match* `VA-08` / `VA-07` (`S23`, chưa lộ chữ) $\rightarrow$ `Spotlight` `VA-07` (`S24`) $\rightarrow$ **Bàn Hồ sơ Nhiều Lớp** (`S25–S27`): thẻ vật lý đục mờ bằng **giảm độ sáng (`dim ~0.45`) chứ KHÔNG dùng độ trong suốt `alpha`** để chữ nền `VA-41` không xuyên thấu qua giấy; nối `1941 PPSh-41 -> PRC Type 50 (không bịa năm 1950) -> 1962 Z1 + MAT-49` $\rightarrow$ `FX-03 Spotlight` trên đoạn `67.a` của `VA-41` (`S28`).
   - **`War in the Sky` (`S42–S50`, `6:47–7:56`):** Tilt dọc nòng pháo `M-46` (`VA-24`) lên mảng trời $\rightarrow$ *Sky Match Cut* `VA-39` (`S43`) $\rightarrow$ `H-21` (`S44`) $\rightarrow$ chân trời `UH-1D` / `AH-1G Cobra` (`S45`) $\rightarrow$ đối xứng `B-52` / `SAM-2` (`S47–S49`) $\rightarrow$ **`8.9 s` không lời (`S50`)**.
2. **Bản quyền, `[BAN-06]` & Điều kiện `MANIFEST.md` (bắt buộc):**
   - `100%` phi thao tác `[BAN-06]`, **cấm `skeletal animation`**; chỉ thêm chữ `"Technical reconstruction"` (`0.0s -> end`, `Q-044`/`SRC-585`) nếu dùng ảnh `T8` tái dựng (`VA-44..46` hiện chưa tạo).
   - **Loại / Tránh:** `VA-06`, `VA-22`, `VA-34`, `VA-42`, `VA-43`; dùng `VA-30` bảo tàng thay `VA-13`.
   - **Khóa chính xác từng ảnh:** `VA-07` (`K-50M`) luôn giữ `contain` (không kéo giãn); `VA-14` (`USAHEC` trophy) tuyệt đối **không** gắn tên Lê Văn Ninh; `VA-16` (`M48`) luôn crop `~7.8%` bỏ viền trắng đen; `VA-18` ghi đúng `T-54` Bảo tàng Hà Nội; `VA-25` (`M14` `noBG`) chứa 2 khẩu trong 1 file PNG $\rightarrow$ lấy phần dưới có hộp tiếp đạn (`y=0.47..1.0`); `VA-26` lấy dải ngang hàng thứ 3 (`y=0.175..0.32`) giữ nguyên hướng ngang; `VA-31` (`M72`) chỉ hiện toàn thân tổng quan (**cấm zoom tem hướng dẫn tiếng Phần Lan**); `VA-41` (`DIA 394` tr. 81) chỉ rọi đoạn `67.a` (**cấm zoom `STOCK CATCH / SELECTOR`**).
   - **Khoảng trống sử liệu (`02`):** Không bịa năm `1950` cho `Type 50`; giữ nguyên phạm vi mẫu `21/30` của `1st Cavalry` (`[F-04]`); giữ `[G-1]`, `[G-3]`, `[G-4]`; `H-01` ở `Research Notes` (không đưa vào `B21`).
   - **Thẩm mỹ & Đóng gói kênh (tham chiếu `VP-021_en` *Who Controlled the Village?*):** Màu *Battlefield Bronze* (`#D6A84E`) / `#0F1216`, font `SourceSerif4-Semibold` + `BeVietnamPro`, `FX-19` pill 2 tầng, `B23` tách đôi `10 s Selected Sources` (`S53`) $\rightarrow$ `15 s Native End Screen` (`S54`).

## 4. Việc Cần Làm Tiếp Theo (Đúng Thứ Tự Gate)
1. **Chạy `QG-7` (`.agents/skills/review-preproduction/SKILL.md` — Phản biện độc lập 5 vai)** trên gói `EP-01 long/en v2.0` (`01`, `02`, `long/03`, `long/04`, `long/en/05`, `05b`, `06`, `06b`, 54 khung + `EP01_moving_preview_3m24_4m37.mp4`):
   - *Lưu ý:* `review-preproduction` chỉ xuất Defect Log 6 trường, không tự ý sửa đè trong lượt review; sửa xong bất kỳ lỗi nào (nếu có) thì trình **🔴 `HG-2`** cho Owner.
2. **Tại 🔴 `HG-2`, xin Owner chốt 3 điểm còn mở:**
   - Duyệt toàn bộ gói tiền kỳ `v2.0` + nghe kiểm `1x` bản giọng thật ghép nhạc/thử chuyển động.
   - Chốt **Phụ đề Phương án A (*Restrained Documentary* `#F5F2EA`, đề xuất)** vs. **B (`highlight: true` `#D6A84E`)** (xem `subtitle_AB_test.jpg` & `EP01_moving_preview_3m24_4m37.mp4`).
   - Owner tạo **`6` file âm thanh mới (`BGM-23..26`, `SFX-51..52`)** theo prompt copy-paste tại [`06b_AUDIO_DESIGN.md` §2b](../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/weapons-of-the-vietnam-war-explained/long/en/06b_AUDIO_DESIGN.md) (hoặc xác nhận dùng fallback kho sẵn để vào dựng ngay).
3. **Sau `HG-2` $\rightarrow$ Tầng 8 (`validate-production` + `use-vidkit`):**
   - Dùng `94/94` MP3 `T01..T94` dựng bản `1080p` chính thức không retime giọng (`< 50 MiB` theo `D-028` hoặc kiểm ngưỡng repo trước khi commit — lưu ý giữ dưới giới hạn, dùng cùng cấu trúc `VP-021_en`), chạy `review-video`, soạn `Publish-Pack.md` + 3 thumbnail (`Concept A` chính), trình **🔴 `HG-3`** (Owner kiểm trên điện thoại).
   - Sau đó hoàn tất `short/en` (`QG-6..QG-8`) khi Owner tạo 12 file TTS `short/en`.

**Prompt tiếp tục cho phiên mới:**
> “Đọc `.agents/HANDOVER.md` (phần `AMN-13 / EP-01` ngày `2026-12-12`) và `EP-01/TRACKING.md`. Triển khai **Tầng 7 (`review-preproduction` — QG-7 Phản biện 5 vai độc lập)** cho gói `v2.0` của `EP-01 long/en` (`weapons-of-the-vietnam-war-explained`). Giữ nguyên toàn bộ ràng buộc `MANIFEST.md`, `[BAN-06]`, không `skeletal animation`, không đụng file dirty của `AMN-15` / `EPIC-042`. Xuất báo cáo lỗi 6 trường (nếu sạch thì chuẩn bị bàn giao trình Owner `HG-2` kèm chọn Phụ đề A vs. B và danh mục tạo `BGM-23..26` / `SFX-51..52`), chạy `status_page.py` + `check_docs.py` và commit riêng file của `AMN-13` lên `main`.”

---
# Handover — EPIC-039 closed (2026-12-03)

EPIC-039 (vidkit: per-scene cache, scene syntax, infrastructure) is done: tasks A to I are in `Tasks/epics/EPIC-039_vidkit-scene-cache-syntax-infra/completed/`.

- The scene cache stays **off by default**. It carries the class-code digest in its salt; an unreadable or mismatching segment is deleted; `prune` runs even when the encoder stops early; `--scene-cache-gb` must be above 0.
- Measured targets not reached: editing one of five scenes costs 76% of a whole build (example target under 30%); OpenCV warp saves 13% of a whole final build (target 26%, owner accepted, D-210).
- Real new-voice rebuild (F AC3): a 2 s longer scene 1 redrew only SC-1; one earlier try that redrew all five scenes (map dataset not yet local) was not reproduced.
- Open review items (not blocking): see `review-D-H.md` section 6: N10 (single-run noise of the H baseline), M8 (repeated phrase always matches the first occurrence) and M9 (OpenCV border pixels are semi-transparent for fractional shifts).
- Environment: optional OpenCV lives in `/tmp/epic39-python` (`PYTHONPATH`); use `TMPDIR=/dev/shm` for tests. Two `test_motion_wiring` tests need OpenCV.
- Delivery: this session pushed to branch `claude/vibrant-cannon-57e6j4`, not `main`; no pull request was opened.


---
# Handover — EPIC-042 / Pilot 01 (2026-12-05)

Owner yêu cầu hoàn thành Pilot 01 rồi trình Human Gate, sau đó yêu cầu push và bàn giao AI khác. Owner đã duyệt art direction và cho phép tiếp tục, không hỏi lại. Worktree `C:/Users/hoang/.codex/worktrees/amn15/Youtube-Plan`, branch `codex/amn15-pilot01`; không PR, không merge trước khi video hoàn tất hoặc Owner yêu cầu (D-173).

Đọc [EPIC-042E Resume](../Tasks/epics/EPIC-042_amn15-complete-pilot01-ecosystem/incomplete/EPIC-042E_implement-presentation-booklet-and-passive-listening-templates.md#resume), [EPIC-042F](../Tasks/epics/EPIC-042_amn15-complete-pilot01-ecosystem/incomplete/EPIC-042F_sync-pilot01-and-render-3-product-rough-cuts.md) và [gói preview](../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/epic042e/README.md). E còn mở; F Draft. Khung giấy TPL-05 có geometry guard nhưng test screenshot độc lập còn thiếu; TPL-06/08 chữ đã tăng và PL dim 0.96. `integration-next/acting.mp4` lặp không báo; `acting-single-exchange.mp4` chỉ 10.42s, không phải PL đầy đủ. Sprite chọn theo speaker/listener, eye-line và cảm xúc. Tập 8 phần, đồng bộ 04/05/06, master, timeline, QC, phone và Studio còn chưa làm. ENV-3 thiếu raqm; manifest VP-026 báo AU-2 cũ. Không gen artwork, không thêm framework; dùng asset và audio hiện có.

**Prompt tiếp tục:** “Tiếp tục EPIC-042 theo `.agents/HANDOVER.md` và Resume E. Hoàn thiện kiểm/sửa text fit TPL-05 và diễn xuất PL theo review Owner, hoàn thiện DoR F và tích hợp Pilot 01 đủ 8 phần cùng booklet và Passive Listening bằng asset/audio hiện có. Dựng và tự kiểm bản thật, xử lý lỗi trong phạm vi, trình Human Gate khi đủ bằng chứng; không hỏi lại quyết định đã duyệt. Cập nhật Resume, board, commit/push worktree AMN-15.”
