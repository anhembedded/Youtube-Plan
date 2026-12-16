# Handover Ngách `AMN-16` — *World Tales Retold (Tiếng Việt)*

- **Ngày cập nhật:** 2026-12-17 (00:14 ICT — Đã **merge `origin/codex/amn16-ali-baba-short` (`4c2d5f41`) về `main`** và **nhét lại `T06` (*"Nhìn đội hình vận chuyển, đúng là bá khí."*, `3,20 s`)** vào `S03`, nâng bản chạy thử lên [`ali-baba-comic-pages-47s.mp4`](Videos/ali-baba-forty-thieves-2026/short/vi/preview/ali-baba-comic-pages-47s.mp4) (`47,73 s`, `15/22` WAV `Trọng Nhân`) song song trọn bộ luật đạo diễn `AMN-15` + `Visual QA 10 tiêu chí` + `QC 2–3 fps/LUFS/SHA-256`)
- **Branch làm việc:** `main` (đã hợp nhất với worktree `codex/amn16-ali-baba-short` theo chỉ đạo trực tiếp của Owner; làm tiếp trên `main` hoặc tách worktree mới theo [D-173](../../Decisions/D-173_per-niche-git-worktree-production.md) khi cần dựng song song)
- **Các đầu việc đang mở:**
  1. **Ali Baba Short · `VP-046_vi`:** [Storyboard mới (`12` shot)](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD.md) · [Trang duyệt](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD_review.html) · [Thiết kế âm](Videos/ali-baba-forty-thieves-2026/short/vi/06b_AUDIO_DESIGN.md) · [Bộ ảnh duyệt](Videos/ali-baba-forty-thieves-2026/short/vi/Image-Prompts-Trailer-Motion-Comic.md) · [`02_SOURCE_DOSSIER.md`](Videos/ali-baba-forty-thieves-2026/02_SOURCE_DOSSIER.md) (`PASS` phạm vi Short).
  2. **Ali Baba Long (`long/vi` · làm cùng/kiểm duyệt trước xuất bản Short):** [`05_SCRIPT.md`](Videos/ali-baba-forty-thieves-2026/long/vi/05_SCRIPT.md) (`Rev 2.6 · 🟡 Draft`) & [`05b_VOICE_PRODUCTION.md`](Videos/ali-baba-forty-thieves-2026/long/vi/05b_VOICE_PRODUCTION.md) (`Rev 2.6 Single-Stream · 🟡 Draft`, đã khóa giọng `Trọng Nhân`).
  3. **Aladdin (`short/vi` · lịch sử `EPIC-049`):** [`05_SCRIPT.md`](Videos/aladdin-hanna-diyab-2026/short/vi/05_SCRIPT.md) (`v2.1 · 🟡 Draft`) & `VP-036_vi` (`v1.0`) được giữ nguyên trong thư mục riêng, không bị ghi đè.

---

## 1. Những Gì Đã Hoàn Tất & Đã Đưa Lên `main`

### 1a. Video dài `ali-baba-forty-thieves-2026` (`long/vi`) — Rev 2.6 (`Entertainment-first Storytelling`)
1. **Đồng bộ Tầng 5 (`05` & `05b` · Rev 2.6):**
   - [`05_SCRIPT.md`](Videos/ali-baba-forty-thieves-2026/long/vi/05_SCRIPT.md) (`Rev 2.6`): **`2.133` tiếng** trên `9` cảnh, `173` ID (`T001..T173`; ngừng dùng `T174..T182` và chuyển phần khảo cứu Galland/Diyab/Bodleian sang Show Notes `§2d`). Hook `T009–T011` đặt thẳng câu hỏi từ tình huống truyện, Cảnh 9 chốt *payoff* nhân vật Morgiana và ghi công văn học thật gọn. `check_narration.py --lang vi`: `201` câu, dài nhất `25` tiếng (`< 35`, `NR-5 PASS`), `6` mục `REVIEW` advisory.
   - [`05b_VOICE_PRODUCTION.md`](Videos/ali-baba-forty-thieves-2026/long/vi/05b_VOICE_PRODUCTION.md) (`Rev 2.6 Single-Stream`): giữ 1 luồng duy nhất dạng section/subsection tại `§4` gồm `173` câu (`67/173` gắn Audio Tags = `38,7%` thuộc allowlist 15 thẻ, `0` `BANNED_TAGS`). `check_voice_sync.py` đạt `0` lỗi (`script_diff_count=0`). Ngoại suy thời lượng: `~659,7s` raw (`194` tiếng/phút) + `~55s` dựng ≈ **`11:55`**.
2. **Thay sạch thẻ cảm xúc cấm (`BANNED_TAGS`) & trạng thái kiểm âm STT:**
   - Hiện `0` thẻ trúng `BANNED_TAGS` (đã thay toàn bộ sang `15` thẻ nhẹ tự nhiên). Scribe STT mẫu Rev 2.3 từng đạt `0` tag đọc thành chữ, nhưng **Rev 2.6 đã sửa lời & tag nên phải test lại STT + nghe kiểm trên take mới** (không kế thừa `PASS`).
3. **Tình trạng Scratch A/B trên đĩa (`long/vi/voice/` — từ đợt Rev 2.3) & Danh sách Re-render Rev 2.6:**
   - Giọng khóa của Owner (`2026-12-16`): **`Trọng Nhân - Warm & Deep Storyteller`** (`suTVCcP9E3x5q1uX2iMu`, `eleven_v4`, `stability=0.42`, `similarity_boost=0.78`, Request Stitching).
   - Trên đĩa có `127/182` `.wav` Rev 2.3 (`38,98 MiB`). Theo `05b §5a`, có **`30` ID đổi payload ở Rev 2.6** so với Rev 2.5 (`25` trong số đó từng có file ở Rev 2.3), cộng thêm các ID đổi từ Rev 2.3 → 2.5 và các ID chưa gen (`T013..035`, `T083..109`, `T160..164`) sẽ tạo hoặc thu lại sau khi hoàn tất Short; `T174..T182` ngừng dùng.

### 1b. Ali Baba Short · bản dựng thử & dàn trang truyện tranh (`VP-046_vi`)
- **Căn cứ.** [Bảng rule AMN-16](Workflow/Bang-Rule-AMN16-van-tat.md) quy định Short `30–45 s`, đợi bản dài duyệt trước sản xuất. Phiên bản hiện có trên `main` đã hoàn tất vòng chuẩn bị giọng, ảnh và dựng thử bố cục dàn trang truyện để Owner duyệt.
- **Giọng đọc & Thời lượng.** Đủ **`22/22` WAV thật** (`short/vi/voice/T01..T22`, giọng `Trọng Nhân` `K1` đã khóa theo [`05b_VOICE_PRODUCTION.md`](Videos/ali-baba-forty-thieves-2026/short/vi/05b_VOICE_PRODUCTION.md)). [Storyboard `12` shot](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD.md) dùng **`15` WAV nguyên câu** (tổng `43,12 s`, gồm `T06` *"bá khí"* tại `S03`), kế hoạch `47,73 s` khi thêm nghỉ, nối cảnh và CTA.
- **Đạo diễn & Hệ thống Luật `CH-8` (`Visual-Storytelling-Direction.md`):**
  - [CH-8 §2a](Channel/Visual-Storytelling-Direction.md#2a-ngôn-ngữ-trang-truyện-và-thứ-tự-điểm-nhìn) dùng ô chủ, ô chen, phản ứng và reset từ `Pilot 01` trên bốn trang; kết hợp `§4` khuyến khích dùng trọn bộ FX `vidkit` (`comic-motion`, `comic-panel`, `comic-fx`, `comic-manpu`, `comic-sfx`, `warp`, `particles`, `effect`, `adjust`) cho tranh tĩnh; `§5–§7` chuẩn hóa `10` phương diện đạo diễn, `Visual QA 10 tiêu chí` và `Animatic/2–3 fps/video-sound/LUFS/SHA-256 QC`.
- **Bản chạy thử & Ảnh thật:**
  - [MP4 dọc `47,73 s`](Videos/ali-baba-forty-thieves-2026/short/vi/preview/ali-baba-comic-pages-47s.mp4) (`540×960`, `30 fps`, giải mã đầy đủ) + [`comic-page-states.jpg`](Videos/ali-baba-forty-thieves-2026/short/vi/preview/comic-page-states.jpg) + `12` khung preview `S01..S12`.
  - [Bộ ảnh](Videos/ali-baba-forty-thieves-2026/short/vi/Image-Prompts-Trailer-Motion-Comic.md) đã có `4` ảnh gốc thật (`Cassim-reference.png`, `S1-door-and-flashback.png`, `S2-threshold-and-return.png`, `S3-acting.png`) và `12` ảnh cắt (`short/vi/images/VA-01..VA-12`).

### 1c. Video ngắn lịch sử `aladdin-hanna-diyab-2026` (`short/vi` · `EPIC-049`)
- Được giữ nguyên hoàn toàn trong thư mục riêng ([`05_SCRIPT.md`](Videos/aladdin-hanna-diyab-2026/short/vi/05_SCRIPT.md) `v2.1` + bản dựng cũ `VP-036_vi` `v1.0` `88,10 s`), không bị ghi đè bởi trailer Ali Baba. Xem tiếp trạng thái tại [`EPIC-049C`](../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/incomplete/EPIC-049C_produce-and-measure.md).

---

## 2. Việc Cần Làm Tiếp Theo Trên PC (Theo Thứ Tự Gate & Quyền Duyệt của Owner)

### 2a. Ali Baba Short · bước kế tiếp sau hợp nhất
1. **Owner duyệt** [trang storyboard](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD_review.html) và [`ali-baba-comic-pages-47s.mp4`](Videos/ali-baba-forty-thieves-2026/short/vi/preview/ali-baba-comic-pages-47s.mp4), nhất là móc mở, câu `T06` *"bá khí"* ở `S03`, lần cửa không mở (`0,70 s`), diễn xuất `VA-07..VA-10`, giọng `Trọng Nhân` và điểm cắt kết.
2. **Chấm `Visual QA 10 tiêu chí` & dựng thử lớp FX `vidkit` (`CH-8 §6–§7`):** rà mép áo `VA-04`, kiểm độ nét từng panel ở khổ đích `1080×1920`, tích hợp các lớp FX `§2c` vào `VP-046_vi/timeline.json` (`comic-motion`, `light-sweep`/`glow`, `impact_frame`, `deadpan_hold`, `comic-panel inset`, `vignette`), soi contact sheet `2–3 fps`, kiểm `video-sound` (`0` khoảng lặng ngoài ý đồ), đo `-14.0 LUFS / ≤ -1.0 dBTP` và lưu `SHA-256`.
3. **Sau khi bản dài được duyệt (`Bang-Rule-AMN16-van-tat.md`),** chốt nguồn hình đủ nét, tên và URL kênh, nhạc gốc, CTA và related video; chạy `QG-7` độc lập, trình `🔴 HG-2` rồi dựng bản cuối để Owner kiểm `1×` trên điện thoại (`🔴 HG-3`).

### 2b. Ali Baba Long (`long/vi` `Rev 2.6` — Bản dài cần duyệt trước khi sản xuất Short)
- Dùng **cùng giọng người kể đã khóa (`Trọng Nhân`, `suTVCcP9E3x5q1uX2iMu`)** chốt lại `K1` vs `K2` cho 6 câu thoại ngắn của bản dài, gen các ID thiếu + re-render các ID đổi payload ở `Rev 2.6`; tải lưu `E-02..E-05` vào `Docs/Evidence/` và thiết kế Tầng 6 bản dài theo chuẩn Motion-Comic `CH-8`.

### 2c. Aladdin (`short/vi` · `EPIC-049C`, giữ làm lịch sử)
- Quyết định giữ nguyên `VP-036_vi` (`88,10 s`) để test đăng nhanh hay tạm dừng `Aladdin` để dồn lực cho `Ali Baba` Long + Short Trailer theo định hướng kể chuyện mới.

---

## Resume

- **Fact · Kết quả đã kiểm.** `origin/codex/amn16-ali-baba-short` (`4c2d5f41`) đã merge vào `main` và đã nhét lại câu `T06` (`"bá khí"`, `3,20 s`) vào `S03`; trọn bộ `22` WAV `Trọng Nhân`, `4` sheet gốc, `12` ảnh `VA-01..VA-12`, [Storyboard `12` shot](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD.md) và [`ali-baba-comic-pages-47s.mp4`](Videos/ali-baba-forty-thieves-2026/short/vi/preview/ali-baba-comic-pages-47s.mp4) (`47,73 s`) hiện nằm cùng bộ rule đạo diễn + `Visual QA` + `QC` trên `main`.
- **Open question · Tiêu chí còn mở.** Owner duyệt bố cục và thứ tự nhìn trên bốn trang, diễn xuất và mạch. Kiểm `Visual QA 10 tiêu chí` cho `VA-01..VA-12` ở `1080×1920`, kiểm độc lập `QG-7`, tên kênh, nhạc gốc và đích CTA còn mở.
- **Blocker.** Sản xuất bản Short phát hành đợi bản dài được duyệt theo [bảng rule](Workflow/Bang-Rule-AMN16-van-tat.md).
- **Next.** Nhận xét/duyệt của Owner theo từng shot → áp dụng FX `§2c` + `QC` `2–3 fps / LUFS / SHA-256` → khóa hình, giọng, phụ đề cho bản dựng `VP-046_vi`.

## 3. Hướng Dẫn Nhanh & Kiểm Định Trước Commit

- **Kiểm định đồng bộ Long (`Rev 2.6`) & Short (`v3.0`):**
  ```powershell
  python .github/scripts/strip_voice_tags.py Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/ali-baba-forty-thieves-2026/long/vi/05b_VOICE_PRODUCTION.md --markdown --check --allow="chuckles,confident,confused,conversational,curious,dryly,excited,measured,mischievously,sad,sarcastic,sober,surprised,thoughtful,warmly"
  python .github/scripts/check_voice_sync.py Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/ali-baba-forty-thieves-2026/long/vi/05b_VOICE_PRODUCTION.md --script Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/ali-baba-forty-thieves-2026/long/vi/05_SCRIPT.md --allow="chuckles,confident,confused,conversational,curious,dryly,excited,measured,mischievously,sad,sarcastic,sober,surprised,thoughtful,warmly" --max-tag-ratio 0.85
  python .github/scripts/check_voice_sync.py Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/ali-baba-forty-thieves-2026/short/vi/05b_VOICE_PRODUCTION.md --script Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/ali-baba-forty-thieves-2026/short/vi/05_SCRIPT.md --allow="chuckles,confident,confused,conversational,curious,dryly,excited,measured,mischievously,sad,sarcastic,sober,surprised,thoughtful,warmly" --max-tag-ratio 0.85
  python .github/scripts/status_page.py
  python .github/scripts/check_docs.py
  ```
- **Ràng buộc Git:** Kiểm tra `git status` trước khi `add`; giữ dung lượng từng tệp `< 50 MiB` (`D-028`), không commit `build/` hay `.env`.
