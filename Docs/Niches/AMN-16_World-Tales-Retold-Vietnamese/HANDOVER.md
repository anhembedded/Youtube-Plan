# Handover Ngách `AMN-16` — *World Tales Retold (Tiếng Việt)*

- **Cập nhật 2026-12-17.** Đã đồng bộ `main`, hoàn tất tạo nhạc `[NO-HUMOR ZONE]` (`bgm-nohumor-58-80.mp3`) & ambience nhà (`amb-house-night.mp3`) bằng ElevenLabs, cập nhật `VP-046_vi/timeline.json` cùng `16/16` ảnh preview, và **đạt `🟢 PASS (QG-7)` sau 3 vòng kiểm độc lập** ([07_REVIEW_REPORT.md](Videos/ali-baba-forty-thieves-2026/short/07_REVIEW_REPORT.md)) — **đang chờ Owner ký duyệt `🔴 HG-2`** trước khi dựng Full HD `1080×1920`.
- **Branch làm việc:** `main` (đã hợp nhất với worktree `codex/amn16-ali-baba-short` theo chỉ đạo trực tiếp của Owner; làm tiếp trên `main` hoặc tách worktree mới theo [D-173](../../Decisions/D-173_per-niche-git-worktree-production.md) khi cần dựng song song)
- **Các đầu việc đang mở:**
  1. **Ali Baba Short · `VP-046_vi`:** **`🟢 PASS (QG-7)` — Chờ Owner `🔴 HG-2`** · [Báo cáo QG-7](Videos/ali-baba-forty-thieves-2026/short/07_REVIEW_REPORT.md) · [Storyboard Rev 2 (`16` shot)](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD.md) · [Trang duyệt](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD_review.html) · [Thiết kế âm Rev 2](Videos/ali-baba-forty-thieves-2026/short/vi/06b_AUDIO_DESIGN.md) · [`02_SOURCE_DOSSIER.md`](Videos/ali-baba-forty-thieves-2026/02_SOURCE_DOSSIER.md) (`SHORT-ONLY PASS`).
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

### 1b. Ali Baba Short · bản đầy đủ thoại

- [Storyboard 16 shot](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD.md) dàn trang theo CH-8. Cảnh đoàn la, kéo vàng, vàng bỏ lại và ngưỡng cửa nhà dùng thêm [tờ S4](Videos/ali-baba-forty-thieves-2026/short/vi/Image-Prompts-Trailer-Motion-Comic.md).
- Bản nghe thử 80,70 s từ 22 WAV Trọng Nhân, tổng 73,76 s thoại. Giữ T06 “bá khí” và T11 “đăng xuất”. Có nhạc gốc tự soạn, room tone, gió, móng la, cửa đá, bao và xu, vó ngựa.
- AAC đo −15,09 LUFS và −1,27 dBTP. 43,66–44,48 s là khoảng im sau T12. Vó vào trước ô ngựa ở 68,16 s. Chờ Owner nghe và duyệt.

### 1c. Video ngắn lịch sử `aladdin-hanna-diyab-2026` (`short/vi` · `EPIC-049`)
- Được giữ nguyên hoàn toàn trong thư mục riêng ([`05_SCRIPT.md`](Videos/aladdin-hanna-diyab-2026/short/vi/05_SCRIPT.md) `v2.1` + bản dựng cũ `VP-036_vi` `v1.0` `88,10 s`), không bị ghi đè bởi trailer Ali Baba. Xem tiếp trạng thái tại [`EPIC-049C`](../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/incomplete/EPIC-049C_produce-and-measure.md).

---

## 2. Việc Cần Làm Tiếp Theo Trên PC (Theo Thứ Tự Gate & Quyền Duyệt của Owner)

### 2a. Ali Baba Short · bước kế tiếp (`🔴 HG-2` → Tầng 8)
1. **Owner ký duyệt `🔴 HG-2` trên [`07_REVIEW_REPORT.md` (§5)](Videos/ali-baba-forty-thieves-2026/short/07_REVIEW_REPORT.md):** xem `16/16` khung [trang storyboard](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD_review.html), chốt các ngoại lệ `Bang-Rule` (`80,70 s`, Short trước Long), miễn trừ `459×816 px` + điều khoản ImageGen, nghe `1×` 22 WAV (`ERR-09` `T05` *"kéo rương"* vs *"thồ rương"*, `"server"` `T15`), và xác nhận nguồn công cụ `bgm-nhac-goc.mp3` (`BGM-01`).
2. **Dựng bản Full HD `1080×1920 @ 30 fps` (Tầng 8 · `validate-production`):** sau khi `🔴 HG-2` được ký (và re-gen `T05` nếu Owner chọn sửa), chạy `vidkit video-build` xuất `.mp4` chính thức từ `produce/VP-046_vi/timeline.json`, soi `contact sheet 2–3 fps`, kiểm `vidkit video-sound` (`SIL-01` `43,66–44,48 s`, `SFX-35` `67,78 s`, `cue HOUSE` `77,34 s`), đo `-14..-15 LUFS / ≤ -1,0 dBTP` và lưu `SHA-256`.
3. **Đóng gói & Trình `🔴 HG-3`:** lập `Publish-Pack.md`, làm thumbnail dọc `1080×1920` (`Bang-Rule`), chốt kênh phát hành & trình Owner kiểm `1×` trên điện thoại (`🔴 HG-3`).

### 2b. Ali Baba Long (`long/vi` `Rev 2.6` — Bản dài cần duyệt trước khi sản xuất Short)
- Dùng **cùng giọng người kể đã khóa (`Trọng Nhân`, `suTVCcP9E3x5q1uX2iMu`)** chốt lại `K1` vs `K2` cho 6 câu thoại ngắn của bản dài, gen các ID thiếu + re-render các ID đổi payload ở `Rev 2.6`; tải lưu `E-02..E-05` vào `Docs/Evidence/` và thiết kế Tầng 6 bản dài theo chuẩn Motion-Comic `CH-8`.

### 2c. Aladdin (`short/vi` · `EPIC-049C`, giữ làm lịch sử)
- Quyết định giữ nguyên `VP-036_vi` (`88,10 s`) để test đăng nhanh hay tạm dừng `Aladdin` để dồn lực cho `Ali Baba` Long + Short Trailer theo định hướng kể chuyện mới.

---

## Resume

- **Fact · Kiểm được.** `VP-046_vi` (`80,70 s`, `22` WAV `Trọng Nhân`, nhạc ElevenLabs `bgm-nohumor-58-80.mp3` & `amb-house-night.mp3`, `16/16` khung xem trước đồng bộ) đã **đạt `🟢 PASS (QG-7)`** (`0` Critical, `0` Major, `1` Minor `ERR-09`) tại [07_REVIEW_REPORT.md](Videos/ali-baba-forty-thieves-2026/short/07_REVIEW_REPORT.md); đã dựng nháp `1080×1920 @ 1 fps` (`_draft1fps.mkv`, `10,81 s`, `DL-1..3 PASS`) và đo `video-sound` **`-14,4 LUFS` / `-1,5 dBFS` peak** (`SIL-01` `43,77–44,58 s`), `vidkit video-doctor 11/11`, `video-check 0 lỗi`, `video-build --lint-only 0 lỗi`.
- **Open question · Còn mở.** `🔴 HG-2` chờ Owner chốt tại [`07_REVIEW_REPORT.md` (§5)](Videos/ali-baba-forty-thieves-2026/short/07_REVIEW_REPORT.md): ngoại lệ `Bang-Rule` (`80,70 s` & Short trước Long), miễn trừ `459×816` + điều khoản ImageGen, nghe `1×` `ERR-09` (`T05` *"kéo rương"* vs *"thồ rương"*) và tên công cụ tạo `bgm-nhac-goc.mp3`.
- **Blocker.** Chưa dựng `.mp4` `1080×1920` chính thức và chưa lập `Publish-Pack.md` cho tới khi Owner ký `🔴 HG-2` (và chốt kênh/thumbnail dọc cho `🔴 HG-3`).
- **Next.** Trình Owner ký duyệt `🔴 HG-2`, sau đó thực hiện `Tầng 8` (`validate-production`) dựng Full HD `1080×1920` từ `produce/VP-046_vi/timeline.json`.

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
