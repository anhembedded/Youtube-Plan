# Handover Ngách `AMN-16` — *World Tales Retold (Tiếng Việt)*

- **Ngày cập nhật:** 2026-12-16 (19:50 ICT — đã nâng cấp chuẩn cấp Ngách [D-237](../../Decisions/D-237_amn16-narrator-meme-voice-acting-and-sync-validation.md): [`rules/00..03`](rules/00_PROJECT_CONSTITUTION.md), [`Channel/`](Channel/README.md) & `check_voice_sync.py`)
- **Branch làm việc:** `main` (commit & push thẳng lên `origin/main` theo yêu cầu Owner khi chuyển sang PC; chưa tách worktree riêng cho `AMN-16` — nếu bước sang dựng hàng loạt nhiều tệp/bản cắt song song, tách worktree theo [D-173](../../Decisions/D-173_per-niche-git-worktree-production.md))
- **Hai đầu việc đang mở:**
  1. **Ali Baba (`long/vi` · ngoài phạm vi `EPIC-049`):** [`05_SCRIPT.md`](Videos/ali-baba-forty-thieves-2026/long/vi/05_SCRIPT.md) (`Rev 2.2 · 🟡 Draft`) & [`05b_VOICE_PRODUCTION.md`](Videos/ali-baba-forty-thieves-2026/long/vi/05b_VOICE_PRODUCTION.md) (`Rev 2.3 · 🟡 Draft`)
  2. **Aladdin (`short/vi` · thuộc [`EPIC-049`](../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/README.md)):** [`05_SCRIPT.md`](Videos/aladdin-hanna-diyab-2026/short/vi/05_SCRIPT.md) (`v1.0 · 🟡 Draft`) & [`05b_VOICE_PRODUCTION.md`](Videos/aladdin-hanna-diyab-2026/short/vi/05b_VOICE_PRODUCTION.md) (`🟡 Draft`)

---

## 1. Những Gì Đã Hoàn Tất & Đã Đưa Lên `main`

### 1a. Video dài `ali-baba-forty-thieves-2026` (`long/vi`) — Rev 2.2 / Rev 2.3
1. **Đồng bộ Tầng 5 (`05` & `05b`):**
   - [`05_SCRIPT.md`](Videos/ali-baba-forty-thieves-2026/long/vi/05_SCRIPT.md) (`Rev 2.2`): bản kể `9` cảnh, `182` ID (`T001..T182`), **`2.165` tiếng** (`9.666` ký tự sạch), có góc nhìn người kể & callback/meme Việt tự nhiên, vẫn giữ vùng nghiêm không pha trò (cái chết Cassim, tang lễ, giải phóng nô lệ). `check_narration.py --lang vi`: `195` câu, dài nhất `30` tiếng (`< 35`, `NR-5 PASS`), `6` mục `REVIEW` advisory.
   - [`05b_VOICE_PRODUCTION.md`](Videos/ali-baba-forty-thieves-2026/long/vi/05b_VOICE_PRODUCTION.md) (`Rev 2.3 Single-Stream`): giữ 1 luồng duy nhất dạng section/subsection tại `§4` gồm đủ `182` câu (`65` câu gắn Audio Tags diễn xuất thuộc allowlist 15 thẻ, `0` `BANNED_TAGS`; bản sạch `CLEAN` rút tự động bằng `strip_voice_tags.py --markdown`).
2. **Thay sạch thẻ cảm xúc cấm (`BANNED_TAGS`) & kiểm âm STT:**
   - Đã thay toàn bộ `9` thẻ thuộc `BANNED_TAGS` sang `15` thẻ nhẹ nhàng, không kịch hóa quá trớn (`[whispers]` → `[measured]` / `[sober]`, `[serious]` → `[sober]` / `[measured]`, `[sighs]` → `[dryly]`, `[annoyed]` → `[conversational]`). Hiện `0` thẻ trúng `BANNED_TAGS`.
   - Kiểm tra chéo qua ElevenLabs Scribe STT (`scribe_v2`, `language_code="vi"`) trên mẫu đại diện cả `15` nhóm thẻ (`T005, T007, T009, T038, T040, T041, T043, T044, T056, T071, T075, T078, T082, T122, T132, T141`): **`0` thẻ bị đọc thành chữ tiếng Anh**.
   - *Lưu ý cần kiểm bằng tai:* ở `T007`, STT nghe `"Chum dầu"` hơi giống `"Chân dầu"`.
3. **Đã tạo & commit `127/182` tệp Scratch A/B Rev 2.3 (`long/vi/voice/`):**
   - Voice: **`Trọng Nhân - Warm & Deep Storyteller`** (`suTVCcP9E3x5q1uX2iMu`, `eleven_v4`, `language_code="vi"`, `stability=0.42`, `similarity_boost=0.78`, `EXPRESSIVE_TAGGED`, `previous_text`/`next_text` Request Stitching trong cùng cảnh, `mp3_44100_192` → `.wav` `44.1 kHz` mono 16-bit).
   - Phạm vi `127` câu: `SC-01` (`T001..T012`), `SC-03` (`T036..T045`), `SC-04` (`T046..T064`), `SC-05` (`T065..T082`), `SC-07` (`T110..T134`), `SC-08` (`T135..T159`), `SC-09` (`T165..T182`).
   - Đo thực tế: `127` tệp `.wav`, **`463,28s` raw** (`1.498` tiếng), tốc độ **`194,0` tiếng/phút**, tổng **`38,98 MiB`** (tệp lớn nhất `0,82 MiB` < `50 MiB`). Ngoại suy full `182` câu (`2.165` tiếng) ở nhịp tự nhiên ≈ **`669,6s` (`11,16` phút raw VO)**; + ngắt dựng khoảng `~12–12,5` phút.
   - `55` câu còn lại **chưa gen** (`SC-02` `T013..T022`, đầu `SC-03` `T023..T035`, `SC-06` `T083..T109`, đầu `SC-09` `T160..T164`), chờ Owner chốt giọng trước khi gen nốt.
   - *Lưu ý về `build/` (gitignored):* `127` tệp `.wav` đơn lẻ đã nằm trong Git (`long/vi/voice/`). Riêng `8` file MP3 ghép sẵn (`build/scratch-preview/scratch_sc*_rev23.mp3`) và `10` tệp đối chứng `SC-03` giọng **`Tung Anh - Narration & Entertainment`** (`cKxI7IOUsPeiDfNgV1cE`, `40,96s` raw, `205,1` tiếng/phút) nằm trong thư mục `build/` (được `.gitignore` bỏ qua) nên **không tự đồng bộ qua Git** sang máy PC.
4. **Tài khoản ElevenLabs (sau đợt Rev 2.3):** gói `creator`, đã dùng `29.465 / 131.000` credits (**còn `101.535` credits**).

### 1b. Video ngắn `aladdin-hanna-diyab-2026` (`short/vi` · De-risk `EPIC-049`)
- Đã có sẵn khung Tầng 5 trên `main`: [`05_SCRIPT.md`](Videos/aladdin-hanna-diyab-2026/short/vi/05_SCRIPT.md) (`320` tiếng, `22` câu `T01..T22`, `🟡 Draft`) và [`05b_VOICE_PRODUCTION.md`](Videos/aladdin-hanna-diyab-2026/short/vi/05b_VOICE_PRODUCTION.md) (`🟡 Draft`), giữ nguyên lời bản `S1` & ghi nhận số đo WAV thật `VP-036_vi` (`73,65s` thô / `88,10s` gồm nghỉ).
- Xem tiếp trạng thái dựng/đăng tại [`EPIC-049C`](../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/incomplete/EPIC-049C_produce-and-measure.md) và bảng dự án tại [`Videos/README.md`](Videos/README.md).

---

## 2. Việc Cần Làm Tiếp Theo Trên PC (Theo Thứ Tự Gate & Quyền Duyệt của Owner)

### 2a. Ali Baba (`long/vi`) — Tiếp tục từ Scratch A/B (Layer 5)
1. **Owner nghe đánh giá & chốt phương án giọng (quyết định của Owner):**
   - Ghép nghe lại `7` cảnh từ `long/vi/voice/` (`SC-01, 03, 04, 05, 07, 08, 09`) nếu trên PC chưa có thư mục `build/scratch-preview/`, hoặc gen thử `SC-03` (`T036..T045`) giọng **`Tung Anh`** (`cKxI7IOUsPeiDfNgV1cE`) để so A/B với **`Trọng Nhân`** (`suTVCcP9E3x5q1uX2iMu`).
   - Kiểm tra bằng tai: độ hóm hỉnh của lời bình/meme, `T007` (`"Chum dầu"`), phát âm `Morgiana`, `Cogia Houssain`, `Bodleian`, `Oxford`, và đoạn chuyển nghiêm từ `T078`.
   - Owner chốt: (a) **Voice ID** & `stability` (hoặc chỉnh câu nào còn gượng), (b) **`K1`** (1 giọng kể thống nhất) hay **`K2`** (tách 6 câu thoại ngắn).
2. **Gen nốt `55` câu còn lại & QC đủ `182/182` câu:**
   - Khi Owner đã chốt giọng, gen `T013..T035`, `T083..T109`, `T160..T164` vào `long/vi/voice/` theo đúng cấu hình đã khóa; chạy STT + nghe kiểm toàn bộ các điểm nối & tên riêng, cập nhật số đo thật toàn bài vào `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md`.
3. **Bắt buộc trước khi chấm `🟢 Pass (QG-5)` và sang Tầng 6–8:**
   - Hoàn thiện hồ sơ chứng cứ: tải lưu bản kiểm chứng cục bộ cho `E-01..E-05` vào `Docs/Evidence/` và lập `02_SOURCE_DOSSIER.md` (cùng các tầng `01`, `03`, `04` theo quy chuẩn 8 tầng nếu tiếp tục làm trọn bộ).
   - Không tự suy diễn `QG-5 PASS` khi thiếu Source Dossier hoặc chưa nghe QC đủ `182` tệp.

### 2b. Aladdin (`short/vi` · `EPIC-049C`)
- Theo [`EPIC-049C`](../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/incomplete/EPIC-049C_produce-and-measure.md): Owner rà lại từ Layer 5 nếu muốn chỉnh script/thời lượng (`88,10s` hiện dưới ngưỡng `120–150s` của `Pilot-Brief`), hoặc duyệt bản dựng `VP-036_vi`, chọn kênh đăng và đo `KPI-1..KPI-7`.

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
- **Ghi chú quy chuẩn mới cấp Ngách (`D-237`):** Đã lập đủ [`rules/00..03`](rules/00_PROJECT_CONSTITUTION.md), [`Channel/README.md`](Channel/README.md), [`Voice-Acting-and-Sound-Direction.md`](Channel/Voice-Acting-and-Sound-Direction.md) và [`Workflow/templates/Meme-Cultural-Research-Log.md`](Workflow/templates/Meme-Cultural-Research-Log.md). Riêng `ali-baba` hiện đã chuyển sang cấu trúc 1 luồng section/subsection (`§4` chứa sẵn Audio Tags, `CLEAN` rút tự động) & kiểm `127` WAV; trước khi chấm `🟢 Pass (QG-5)` cho video tương lai hoặc `ali-baba`, bổ sung nhật ký meme (`MF-nn`) theo mẫu mới và hoàn thiện `02_SOURCE_DOSSIER.md`.
- **Ràng buộc Git:** Kiểm tra `git status` trước khi `add`; giữ dung lượng từng tệp `< 50 MiB` (`D-028`), không commit `build/` hay `.env`.

**Prompt tiếp nối cho AI trên PC:**
> "Đọc `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/HANDOVER.md`, `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md` của `ali-baba-forty-thieves-2026/long/vi`. Ghép nhanh MP3 nghe thử từ `127` file `.wav` có sẵn ở `long/vi/voice/` vào `build/scratch-preview/` (và tạo 10 câu `SC-03` giọng `Tung Anh` nếu cần nghe đối chứng trên PC), sau đó đợi tôi nghe và chốt Voice ID + `K1`/`K2` trước khi gen `55` câu còn lại."
