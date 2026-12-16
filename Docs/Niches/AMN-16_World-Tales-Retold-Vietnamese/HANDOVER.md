# Handover Ngách `AMN-16` — *World Tales Retold (Tiếng Việt)*

- **Ngày cập nhật:** 2026-12-16 (19:50 ICT — đã nâng cấp chuẩn cấp Ngách [D-237](../../Decisions/D-237_amn16-narrator-meme-voice-acting-and-sync-validation.md): [`rules/00..03`](rules/00_PROJECT_CONSTITUTION.md), [`Channel/`](Channel/README.md) & `check_voice_sync.py`)
- **Branch làm việc:** `main` (commit & push thẳng lên `origin/main` theo yêu cầu Owner khi chuyển sang PC; chưa tách worktree riêng cho `AMN-16` — nếu bước sang dựng hàng loạt nhiều tệp/bản cắt song song, tách worktree theo [D-173](../../Decisions/D-173_per-niche-git-worktree-production.md))
- **Hai đầu việc đang mở:**
  1. **Ali Baba (`long/vi` · ngoài phạm vi `EPIC-049`):** [`05_SCRIPT.md`](Videos/ali-baba-forty-thieves-2026/long/vi/05_SCRIPT.md) (`Rev 2.5 · 🟡 Draft`) & [`05b_VOICE_PRODUCTION.md`](Videos/ali-baba-forty-thieves-2026/long/vi/05b_VOICE_PRODUCTION.md) (`Rev 2.5 Single-Stream · 🟡 Draft`)
  2. **Aladdin (`short/vi` · thuộc [`EPIC-049`](../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/README.md)):** [`05_SCRIPT.md`](Videos/aladdin-hanna-diyab-2026/short/vi/05_SCRIPT.md) (`v2.1 · 🟡 Draft`) & [`05b_VOICE_PRODUCTION.md`](Videos/aladdin-hanna-diyab-2026/short/vi/05b_VOICE_PRODUCTION.md) (`v2.1 Single-Stream · 🟡 Draft`)

---

## 1. Những Gì Đã Hoàn Tất & Đã Đưa Lên `main`

### 1a. Video dài `ali-baba-forty-thieves-2026` (`long/vi`) — Rev 2.5 (Narrator Craft, Meme & Sound Pass)
1. **Đồng bộ Tầng 5 (`05` & `05b` · Rev 2.5):**
   - [`05_SCRIPT.md`](Videos/ali-baba-forty-thieves-2026/long/vi/05_SCRIPT.md) (`Rev 2.5`): bản kể `9` cảnh, `182` ID (`T001..T182`), **`2.211` tiếng** (`9.867` ký tự sạch), bổ sung góc nhìn người kể, `Meme & Cultural Relevance Pass (MF-01..MF-06)` với nguồn báo chí 10–16/12/2026 (khai báo trung thực giới hạn truy cập Facebook/TikTok/Threads), và chỉ dẫn `Audio Cue` chống *laugh track*/*fake SFX*. `check_narration.py --lang vi`: `205` câu, dài nhất `30` tiếng (`< 35`, `NR-5 PASS`), `6` mục `REVIEW` advisory.
   - [`05b_VOICE_PRODUCTION.md`](Videos/ali-baba-forty-thieves-2026/long/vi/05b_VOICE_PRODUCTION.md) (`Rev 2.5 Single-Stream`): giữ 1 luồng duy nhất dạng section/subsection tại `§4` gồm đủ `182` câu (`68/182` câu gắn Audio Tags = `37,4%` thuộc allowlist 15 thẻ, `0` `BANNED_TAGS`; bản sạch `CLEAN` rút tự động bằng `strip_voice_tags.py --markdown`). `check_voice_sync.py` đạt `0` lỗi (`script_diff_count=0`).
   - *Đánh giá nội bộ trên văn bản (Rev 2.2/2.3 → Rev 2.5, chưa phải nghiệm thu audio thực tế):* Cá tính người kể `7 → 8,5/10`; Sự hóm hỉnh `6 → 8,5/10`; Bắt trend văn hóa Việt `5 → 8/10`; Chỉ dẫn diễn xuất `7,5 → 9/10`; Thiết kế âm thanh `7 → 8,5/10`.
2. **Thay sạch thẻ cảm xúc cấm (`BANNED_TAGS`) & trạng thái kiểm âm STT:**
   - Đã thay toàn bộ `9` thẻ thuộc `BANNED_TAGS` sang `15` thẻ nhẹ nhàng, không kịch hóa quá trớn (`[whispers]` → `[measured]` / `[sober]`, `[serious]` → `[sober]` / `[measured]`, `[sighs]` → `[dryly]`, `[annoyed]` → `[conversational]`). Hiện `0` thẻ trúng `BANNED_TAGS`.
   - Kiểm tra Scribe STT (`scribe_v2`) trên mẫu Rev 2.3 ghi nhận **`0` thẻ bị đọc thành chữ tiếng Anh** (`T007` STT cũ nghe `"Chum dầu"` hơi giống `"Chân dầu"`). **Lưu ý:** vì `Rev 2.5` đã sửa `17` câu lời & `19` câu payload, cần chạy lại STT và nghe lại trên các take đổi mới (không kế thừa `PASS` từ Rev 2.3).
3. **Tình trạng Scratch A/B trên đĩa (`long/vi/voice/` — từ đợt Rev 2.3) & Danh sách Re-render Rev 2.5:**
   - Voice thử: **`Trọng Nhân - Warm & Deep Storyteller`** (`suTVCcP9E3x5q1uX2iMu`, `eleven_v4`, `language_code="vi"`, `stability=0.42`, `similarity_boost=0.78`, Request Stitching).
   - Trên đĩa hiện có `127/182` `.wav` của Rev 2.3 (`463,28s` raw, `194,0` tiếng/phút, `38,98 MiB`); ngoại suy Rev 2.5 (`2.211` tiếng) ≈ **`683,8s` (`11,40` phút raw VO)**, + đệm dựng ≈ `12:19`.
   - **Tác động của Rev 2.5 (`§5a`):** `19` ID đổi payload (`17` ID đổi lời: `T007, T021, T025, T040, T048, T052, T057, T063, T074, T094, T106, T125, T133, T144, T146, T158, T168` + `2` ID đổi Tag `T043, T126`), làm **`15` take Rev 2.3 cũ mất hiệu lực** (`T007, T040, T043, T048, T052, T057, T063, T074, T125, T126, T133, T144, T146, T158, T168`) cùng các ID hàng xóm Stitching; cộng thêm **`55` câu chưa từng gen** (`T013..035`, `T083..109`, `T160..164`) đều **chờ Owner chốt giọng trước khi gen/re-render**.
   - *Lưu ý về `build/` (gitignored):* `127` tệp `.wav` đơn lẻ đã nằm trong Git (`long/vi/voice/`). Riêng `8` file MP3 ghép sẵn (`build/scratch-preview/scratch_sc*_rev23.mp3`) và `10` tệp đối chứng `SC-03` giọng **`Tung Anh - Narration & Entertainment`** (`cKxI7IOUsPeiDfNgV1cE`, `40,96s` raw, `205,1` tiếng/phút) nằm trong thư mục `build/` (được `.gitignore` bỏ qua) nên **không tự đồng bộ qua Git** sang máy PC.
4. **Tài khoản ElevenLabs (sau đợt Rev 2.3):** gói `creator`, đã dùng `29.465 / 131.000` credits (**còn `101.535` credits**).

### 1b. Video ngắn `aladdin-hanna-diyab-2026` (`short/vi` · De-risk `EPIC-049`)
- Đã nâng Tầng 5 lên **`v2.1` (`Discovery, Meme & Attribution Pass` · `D-237` Single-Stream)** trên `main`: [`05_SCRIPT.md`](Videos/aladdin-hanna-diyab-2026/short/vi/05_SCRIPT.md) (`432` tiếng, `28` câu `T01..T28`, `NR-5 PASS` câu dài nhất `19` tiếng `<= 25`; giới hạn đúng phạm vi hook bản thảo cổ, dùng `tháng 3/1709` và `từ 1712` theo đối chiếu bổ sung `TIME`/`Horta`/`John Payne`/`AramcoWorld`/`Guardian`, bổ sung `MF-01/MF-02` và `I-01..I-08`) và [`05b_VOICE_PRODUCTION.md`](Videos/aladdin-hanna-diyab-2026/short/vi/05b_VOICE_PRODUCTION.md) (`Single-Stream` `§4` gồm `18/28` câu gắn Audio Tags = `64,3%`, `check_voice_sync.py` `0` lỗi). Ngoại suy thời lượng `v2.1` ở `194` tiếng/phút ≈ `133,6 s` raw + `~13 s` đệm = **`~146,6 s` (`2:27`)** (lưu ý nếu giữ giọng local cũ `260,7` tiếng/phút sẽ chỉ `~112 s`, có thể dưới `120 s`).
- Bản dựng cũ `v1.0` (`VP-036_vi`, `320` tiếng, `73,65s` thô / `88,10s` gồm nghỉ bằng `giongHaiNgoai`) vẫn được giữ nguyên làm mốc so sánh cho tới khi Owner chốt giữ `VP-036_vi` hay thu/dựng `v2.1`. Xem tiếp tại [`EPIC-049C`](../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/incomplete/EPIC-049C_produce-and-measure.md) và [`Videos/README.md`](Videos/README.md).

---

## 2. Việc Cần Làm Tiếp Theo Trên PC (Theo Thứ Tự Gate & Quyền Duyệt của Owner)

### 2a. Ali Baba (`long/vi`) — Tiếp tục từ Scratch A/B (Layer 5)
1. **Owner nghe đánh giá & chốt phương án giọng (quyết định của Owner):**
   - Ghép nghe lại `7` cảnh từ `long/vi/voice/` (`SC-01, 03, 04, 05, 07, 08, 09`) nếu trên PC chưa có thư mục `build/scratch-preview/`, hoặc gen thử `SC-03` (`T036..T045`) giọng **`Tung Anh`** (`cKxI7IOUsPeiDfNgV1cE`) để so A/B với **`Trọng Nhân`** (`suTVCcP9E3x5q1uX2iMu`).
   - Kiểm tra bằng tai: độ hóm hỉnh của lời bình/meme, `T007` (`"Chum dầu"`), phát âm `Morgiana`, `Cogia Houssain`, `Bodleian`, `Oxford`, và đoạn chuyển nghiêm từ `T078`.
   - Owner chốt: (a) **Voice ID** & `stability` (hoặc chỉnh câu nào còn gượng), (b) **`K1`** (1 giọng kể thống nhất) hay **`K2`** (tách 6 câu thoại ngắn).
2. **Gen nốt `55` câu chưa có + re-render `15` take cũ đổi ở Rev 2.5 (`§5a`) & QC đủ `182/182` câu:**
   - Khi Owner đã chốt giọng, gen `T013..T035`, `T083..T109`, `T160..T164` và re-render `15` take bị ảnh hưởng (`T007, T040, T043, T048, T052, T057, T063, T074, T125, T126, T133, T144, T146, T158, T168` + hàng xóm Stitching nếu đổi) vào `long/vi/voice/`; chạy lại STT + nghe kiểm toàn bộ các điểm nối & tên riêng (`Morgiana`, `Cogia Houssain`, `Bodleian`, `Oxford`, `server`, `cabin`), cập nhật số đo thật toàn bài vào `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md`.
3. **Bắt buộc trước khi chấm `🟢 Pass (QG-5)` và sang Tầng 6–8:**
   - Hoàn thiện hồ sơ chứng cứ: tải lưu bản kiểm chứng cục bộ cho `E-01..E-05` vào `Docs/Evidence/` và lập `02_SOURCE_DOSSIER.md` (cùng các tầng `01`, `03`, `04` theo quy chuẩn 8 tầng nếu tiếp tục làm trọn bộ).
   - Không tự suy diễn `QG-5 PASS` khi thiếu Source Dossier hoặc chưa nghe QC đủ `182` tệp.

### 2b. Aladdin (`short/vi` · `EPIC-049C`)
- Theo [`EPIC-049C`](../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/incomplete/EPIC-049C_produce-and-measure.md) và `05/05b v2.1`: Owner chốt một trong hai hướng: (1) giữ bản `v1.0` `VP-036_vi` (`88,10 s`) để đăng test nhanh, hoặc (2) duyệt kịch bản **`v2.1` (`432` tiếng, ngoại suy `~146,6 s` ở `194` tiếng/phút)** và chọn giọng (`giongHaiNgoai` hay `Eleven v4`), sau đó đồng bộ Tầng 6–8 (`B01/B03/B04/B06` caption, thêm hình `F-11`, nâng cấp `IL-7`/`IL-8` `9:16`, title mới và màn cuối `§8`) rồi đo `KPI-1..KPI-7`.

---

## 3. Hướng Dẫn Nhanh Khi Lên PC & Ràng Buộc Git

```powershell
git checkout main
git pull --ff-only origin main
```

- **Biến môi trường cục bộ:** Đảm bảo file `.env` ở gốc repo trên PC có `ELEVENLABS_API_KEY` (không bao giờ commit `.env`).
- **Tạo lại `7` file MP3 nghe thử theo cảnh trên PC (không cần gọi lại API cho Trọng Nhân):** có thể dùng `ffmpeg` nối các tệp `long/vi/voice/*.wav` của `SCRATCH_REV23_IDS` (`SC-01, 03(T036..T045), 04, 05, 07, 08, 09`) với `0,35s` khoảng lặng giữa các câu vào `build/scratch-preview/`.
- **Kiểm định trước mọi lần commit:**
  ```powershell
  python .github/scripts/strip_voice_tags.py Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/ali-baba-forty-thieves-2026/long/vi/05b_VOICE_PRODUCTION.md --markdown --check --allow="chuckles,confident,confused,conversational,curious,dryly,excited,measured,mischievously,sad,sarcastic,sober,surprised,thoughtful,warmly"
  python .github/scripts/check_voice_sync.py Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/ali-baba-forty-thieves-2026/long/vi/05b_VOICE_PRODUCTION.md --script Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/ali-baba-forty-thieves-2026/long/vi/05_SCRIPT.md --allow="chuckles,confident,confused,conversational,curious,dryly,excited,measured,mischievously,sad,sarcastic,sober,surprised,thoughtful,warmly" --max-tag-ratio 0.85
  python .github/scripts/status_page.py
  python .github/scripts/check_docs.py
  ```
- **Ghi chú quy chuẩn mới cấp Ngách (`D-237`):** Đã lập đủ [`rules/00..03`](rules/00_PROJECT_CONSTITUTION.md), [`Channel/README.md`](Channel/README.md), [`Voice-Acting-and-Sound-Direction.md`](Channel/Voice-Acting-and-Sound-Direction.md) và [`Workflow/templates/Meme-Cultural-Research-Log.md`](Workflow/templates/Meme-Cultural-Research-Log.md). Riêng `ali-baba` hiện đã nâng lên **Rev 2.5** (`Single-Stream` tại `§4`, kèm nhật ký `MF-01..MF-06` trong `05 §1b` và danh sách `re-render` tại `05b §5a`); trước khi chấm `🟢 Pass (QG-5)`, cần hoàn thiện `02_SOURCE_DOSSIER.md` + lưu `Evidence/` (`E-01..E-05`) và vượt `Voice Quality Gate` trên audio thật Rev 2.5.
- **Ràng buộc Git:** Kiểm tra `git status` trước khi `add`; giữ dung lượng từng tệp `< 50 MiB` (`D-028`), không commit `build/` hay `.env`.

**Prompt tiếp nối cho AI trên PC:**
> "Đọc `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/HANDOVER.md`, `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md` của `ali-baba-forty-thieves-2026/long/vi`. Ghép nhanh MP3 nghe thử từ `127` file `.wav` có sẵn ở `long/vi/voice/` vào `build/scratch-preview/` (và tạo 10 câu `SC-03` giọng `Tung Anh` nếu cần nghe đối chứng trên PC), sau đó đợi tôi nghe và chốt Voice ID + `K1`/`K2` trước khi gen `55` câu còn lại."
