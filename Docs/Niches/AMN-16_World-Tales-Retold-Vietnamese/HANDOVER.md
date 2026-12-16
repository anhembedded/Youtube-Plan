# Handover Ngách `AMN-16` — *World Tales Retold (Tiếng Việt)*

- **Ngày cập nhật:** 2026-12-16 (23:16 ICT — Nâng cấp chuẩn Storyboard Tầng 6 của `AMN-16` sang **Motion-Comic & Cinematic Storytelling (`CH-8` / `BP-03`)** học từ `AMN-15 pilot01`; hoàn tất Tầng 2 + Tầng 6 `Ali Baba Short` (`18` nhịp Motion-Comic, `18/18` wireframe preview, `0` lỗi validation) + mở khung `VP-046_vi`; sẵn sàng chờ Owner chốt giọng & tạo `3` tờ ảnh)
- **Branch làm việc:** `main` (commit & push thẳng lên `origin/main` theo yêu cầu Owner khi chuyển sang PC; chưa tách worktree riêng cho `AMN-16` — nếu bước sang dựng hàng loạt nhiều tệp/bản cắt song song, tách worktree theo [D-173](../../Decisions/D-173_per-niche-git-worktree-production.md))
- **Các đầu việc đang mở:**
  1. **Ali Baba Short (`short/vi` · Ưu tiên đang làm trước · Story Narrative Trailer `VP-046_vi`):** [`02_SOURCE_DOSSIER.md`](Videos/ali-baba-forty-thieves-2026/02_SOURCE_DOSSIER.md) (`PASS` Short) · [`05_SCRIPT.md`](Videos/ali-baba-forty-thieves-2026/short/vi/05_SCRIPT.md) (`v3.0`) · [`05b_VOICE_PRODUCTION.md`](Videos/ali-baba-forty-thieves-2026/short/vi/05b_VOICE_PRODUCTION.md) (`v3.0`) · [`06_VISUAL_STORYBOARD.md`](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD.md) (`v2.0 Motion-Comic · 🟡 Draft`) · [`06b_AUDIO_DESIGN.md`](Videos/ali-baba-forty-thieves-2026/short/vi/06b_AUDIO_DESIGN.md) (`🟡 Draft`) · [`Image-Prompts-Trailer-Motion-Comic.md`](Videos/ali-baba-forty-thieves-2026/short/vi/Image-Prompts-Trailer-Motion-Comic.md)
  2. **Ali Baba Long (`long/vi` · Làm sau Short):** [`05_SCRIPT.md`](Videos/ali-baba-forty-thieves-2026/long/vi/05_SCRIPT.md) (`Rev 2.6 · 🟡 Draft`) & [`05b_VOICE_PRODUCTION.md`](Videos/ali-baba-forty-thieves-2026/long/vi/05b_VOICE_PRODUCTION.md) (`Rev 2.6 Single-Stream · 🟡 Draft`; cần cập nhật Tầng 6 theo chuẩn Motion-Comic mới khi bước vào làm Long)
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
   - Voice thử: **`Trọng Nhân - Warm & Deep Storyteller`** (`suTVCcP9E3x5q1uX2iMu`, `eleven_v4`, `stability=0.42`, `similarity_boost=0.78`, Request Stitching); đối chứng `SC-03`: **`Tung Anh`** (`cKxI7IOUsPeiDfNgV1cE`).
   - Trên đĩa có `127/182` `.wav` Rev 2.3 (`38,98 MiB`). Theo `05b §5a`, có **`30` ID đổi payload ở Rev 2.6** so với Rev 2.5 (`25` trong số đó từng có file ở Rev 2.3), cộng thêm các ID đổi từ Rev 2.3 → 2.5 và các ID chưa gen (`T013..035`, `T083..109`, `T160..164`) đều **chờ Owner chốt giọng trước khi gen/re-render**; `T174..T182` ngừng dùng.
   - *Lưu ý về `build/` (gitignored):* các MP3 ghép sẵn và 10 tệp `Tung Anh` không qua Git. Tài khoản ElevenLabs sau đợt Rev 2.3: dùng `29.465 / 131.000` credits (còn `101.535` credits).

### 1b. Video ngắn `ali-baba-forty-thieves-2026` (`short/vi`) — Story Narrative Trailer `v3.0` (`VP-046_vi`, Motion-Comic `18` nhịp)
- **Tầng 2 (`QG-2 PASS` phạm vi Short):** Lưu trực tiếp Galland 1806 ([`SRC-638.txt`](../../Evidence/SRC-638.txt), `88.847` ký tự) & Gutenberg #37679 ([`SRC-639.txt`](../../Evidence/SRC-639.txt), `28.223` ký tự); khóa `F-01..F-06` trong [`02_SOURCE_DOSSIER.md`](Videos/ali-baba-forty-thieves-2026/02_SOURCE_DOSSIER.md) (`E-02..E-05` của Long giữ trạng thái `LONG-DEFERRED`).
- **Tầng 5 (`QG-5` văn bản sạch, chưa thu âm):** [`05_SCRIPT.md`](Videos/ali-baba-forty-thieves-2026/short/vi/05_SCRIPT.md) (`v3.0`) & [`05b_VOICE_PRODUCTION.md`](Videos/ali-baba-forty-thieves-2026/short/vi/05b_VOICE_PRODUCTION.md) (`v3.0 Single-Stream`): `7` beat (`B01..B07`), `22` ID (`T01..T22`, `14/22` gắn Audio Tags = `63,6%`), **`237` tiếng**, ngoại suy `73,3s` raw + `~8s` dựng/màn cuối ≈ **`81,3s` (`1:21`, mục tiêu `60–90 s`)**. `check_voice_sync.py` `0` lỗi, `strip_voice_tags.py` `0` lỗi, `check_narration.py` `NR-5 PASS`.
- **Quy chuẩn mới & Tầng 6 Motion-Comic (`CH-8` / `BP-03`, hoàn tất chờ ảnh & voice):**
  - Nâng cấp hệ thống quy tắc `AMN-16` ([`Visual-Storytelling-Direction.md`](Channel/Visual-Storytelling-Direction.md), [`visual-references/README.md`](Channel/visual-references/README.md), [`Production-Standard.md`](Workflow/Production-Standard.md), [`Style-Menu.md`](Workflow/Style-Menu.md), [`rules/01`](rules/01_EDITORIAL_RULES.md), [`rules/03`](rules/03_STYLE_GUIDE.md)) sang ngữ pháp **Motion-Comic** (kế thừa từ `AMN-15 pilot01`: `HERO_PLATE`, `ACTING_SHEET` `2×2`, `COMIC_PAGE` `Split`/`Inset`/`1→2→3`, `Particles`/`LightSweep`/`Vignette`/`Gloom`, `J/L-cut`).
  - Thiết kế [`06_VISUAL_STORYBOARD.md`](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD.md) (`18` nhịp `S01..S18` / `81s`), [`06b_AUDIO_DESIGN.md`](Videos/ali-baba-forty-thieves-2026/short/vi/06b_AUDIO_DESIGN.md) (`100%` kho âm thanh sẵn), `18/18` khung wireframe tại [`06_VISUAL_STORYBOARD_review.html`](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD_review.html), bộ prompt `3` tờ ảnh [`Image-Prompts-Trailer-Motion-Comic.md`](Videos/ali-baba-forty-thieves-2026/short/vi/Image-Prompts-Trailer-Motion-Comic.md) (`2` tờ `2×4` + `1` `ACTING_SHEET` `2×2` = `20` ô) và mở khung [`VP-046_vi`](Videos/ali-baba-forty-thieves-2026/produce/VP-046_vi/project.json).
  - Kiểm chứng tự động đạt toàn bộ: `check_stock.py` (`22` mã, `0` thiếu), `craft_signals.py` (`18` shot, `0/16` cờ cảnh báo), `storyboard_html.py --check-previews` (`18/18`), `test_project_ids` (`OK`), `check_docs.py` (`OK: 1937 files`).

### 1c. Video ngắn lịch sử `aladdin-hanna-diyab-2026` (`short/vi` · `EPIC-049`)
- Được giữ nguyên hoàn toàn trong thư mục riêng ([`05_SCRIPT.md`](Videos/aladdin-hanna-diyab-2026/short/vi/05_SCRIPT.md) `v2.1` + bản dựng cũ `VP-036_vi` `v1.0` `88,10 s`), không bị ghi đè bởi trailer Ali Baba `v3.0`. Xem tiếp trạng thái tại [`EPIC-049C`](../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/incomplete/EPIC-049C_produce-and-measure.md).

---

## 2. Việc Cần Làm Tiếp Theo Trên PC (Theo Thứ Tự Gate & Quyền Duyệt của Owner)

### 2a. Ali Baba Short (`short/vi` · `VP-046_vi` — Làm ngay khi Owner chốt 2 mục chờ duyệt)
1. **Owner nghe & chốt giọng (cổng duyệt Owner):**
   - Trong `long/vi/voice/` đã có sẵn `127` file WAV của **`Trọng Nhân`** (`suTVCcP9E3x5q1uX2iMu` — ví dụ mở nghe `T063_narrator_sc04.wav`, `T071_narrator_sc05.wav`, `T074_narrator_sc05.wav`). Bản thử đối chứng **`Tung Anh`** (`cKxI7IOUsPeiDfNgV1cE`) nằm trong `build/` cũ không qua Git.
   - Owner chốt: chọn `Trọng Nhân` vs `Tung Anh` (hoặc chạy A/B thử `2–3` câu trước) vs giọng nhân bản Owner (`D-225`), và chốt `K1` (khuyến nghị cho Short) vs `K2` -> cấp phép gen `22` file WAV `T01..T22` vào `short/vi/voice/`.
2. **Owner tạo `3` tờ ảnh (cổng tạo ảnh Owner):**
   - Chạy `3` prompt trong [`Image-Prompts-Trailer-Motion-Comic.md`](Videos/ali-baba-forty-thieves-2026/short/vi/Image-Prompts-Trailer-Motion-Comic.md) (`Tờ S1` `2×4`, `Tờ S2` `2×4` tham chiếu S1, `Tờ S3` `ACTING_SHEET` `2×2` tham chiếu S1), lưu vào `short/vi/sheets/`.
3. **Cắt ảnh, dựng `VP-046_vi` & qua `QG-7`/`QG-8`:**
   - Cắt sắc nét `20` ô `VA-01..VA-20` vào `short/vi/images/`, đo thời lượng từng câu WAV thật, viết `produce/VP-046_vi/timeline.json` với `vidkit` (`Inset`, `Split`, `Acting Hold`, `Particles`, `LightSweep`, `Gloom`, `Vignette`, `P1` phụ đề, `L-cut SFX-35`), chạy `QG-7` độc lập + `review-video` rồi trình `🔴 HG-2`/`HG-3`.

### 2b. Ali Baba Long (`long/vi` `Rev 2.6` — Sau khi hoàn tất Short)
- Sau khi khóa Voice cho Short, dùng **cùng giọng người kể** gen các ID thiếu + re-render các ID đổi payload ở `Rev 2.6`; tải lưu `E-02..E-05` vào `Docs/Evidence/` và thiết kế Tầng 6 bản dài theo chuẩn Motion-Comic `CH-8`.

### 2c. Aladdin (`short/vi` · `EPIC-049C`, giữ làm lịch sử)
- Quyết định giữ nguyên `VP-036_vi` (`88,10 s`) để test đăng nhanh hay tạm dừng `Aladdin` để dồn lực cho `Ali Baba` Long + Short Trailer theo định hướng kể chuyện mới.

---

## 3. Hướng Dẫn Nhanh & Kiểm Định Trước Commit

```powershell
git checkout main
git pull --ff-only origin main
```

- **Kiểm định đồng bộ Long (`Rev 2.6`) & Short (`v3.0`):**
  ```powershell
  python .github/scripts/strip_voice_tags.py Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/ali-baba-forty-thieves-2026/long/vi/05b_VOICE_PRODUCTION.md --markdown --check --allow="chuckles,confident,confused,conversational,curious,dryly,excited,measured,mischievously,sad,sarcastic,sober,surprised,thoughtful,warmly"
  python .github/scripts/check_voice_sync.py Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/ali-baba-forty-thieves-2026/long/vi/05b_VOICE_PRODUCTION.md --script Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/ali-baba-forty-thieves-2026/long/vi/05_SCRIPT.md --allow="chuckles,confident,confused,conversational,curious,dryly,excited,measured,mischievously,sad,sarcastic,sober,surprised,thoughtful,warmly" --max-tag-ratio 0.85
  python .github/scripts/check_voice_sync.py Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/ali-baba-forty-thieves-2026/short/vi/05b_VOICE_PRODUCTION.md --script Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/ali-baba-forty-thieves-2026/short/vi/05_SCRIPT.md --allow="chuckles,confident,confused,conversational,curious,dryly,excited,measured,mischievously,sad,sarcastic,sober,surprised,thoughtful,warmly" --max-tag-ratio 0.85
  python .github/scripts/status_page.py
  python .github/scripts/check_docs.py
  ```
- **Ràng buộc Git:** Kiểm tra `git status` trước khi `add`; giữ dung lượng từng tệp `< 50 MiB` (`D-028`), không commit `build/` hay `.env`.
