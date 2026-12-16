# Handover Ngách `AMN-16` — *World Tales Retold (Tiếng Việt)*

- **Ngày cập nhật:** 2026-12-16 (22:35 ICT — Owner chốt định hướng cốt lõi: **`AMN-16` là kênh kể chuyện có chiều sâu (*Entertainment-first Storytelling*), không phải kênh kiến thức dùng truyện làm ví dụ**; nâng `Ali Baba` `long/vi` lên `Rev 2.6` + mở `Ali Baba` `short/vi` `v3.0 Story Trailer`; bảo toàn lịch sử `Aladdin`)
- **Branch làm việc:** `main` (commit & push thẳng lên `origin/main` theo yêu cầu Owner khi chuyển sang PC; chưa tách worktree riêng cho `AMN-16` — nếu bước sang dựng hàng loạt nhiều tệp/bản cắt song song, tách worktree theo [D-173](../../Decisions/D-173_per-niche-git-worktree-production.md))
- **Các đầu việc đang mở:**
  1. **Ali Baba Long (`long/vi` · ngoài phạm vi `EPIC-049`):** [`05_SCRIPT.md`](Videos/ali-baba-forty-thieves-2026/long/vi/05_SCRIPT.md) (`Rev 2.6 · 🟡 Draft`) & [`05b_VOICE_PRODUCTION.md`](Videos/ali-baba-forty-thieves-2026/long/vi/05b_VOICE_PRODUCTION.md) (`Rev 2.6 Single-Stream · 🟡 Draft`)
  2. **Ali Baba Short (`short/vi` · Story Narrative Trailer `ali-baba-forty-thieves-2026-trailer-cassim`):** [`05_SCRIPT.md`](Videos/ali-baba-forty-thieves-2026/short/vi/05_SCRIPT.md) (`v3.0 · 🟡 Draft`) & [`05b_VOICE_PRODUCTION.md`](Videos/ali-baba-forty-thieves-2026/short/vi/05b_VOICE_PRODUCTION.md) (`v3.0 Single-Stream · 🟡 Draft`)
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

### 1b. Video ngắn `ali-baba-forty-thieves-2026` (`short/vi`) — Story Narrative Trailer `v3.0` (`ali-baba-forty-thieves-2026-trailer-cassim`)
- Tạo mới bộ Layer 5 cho Short Trailer dẫn về Ali Baba Long: [`05_SCRIPT.md`](Videos/ali-baba-forty-thieves-2026/short/vi/05_SCRIPT.md) (`v3.0`) & [`05b_VOICE_PRODUCTION.md`](Videos/ali-baba-forty-thieves-2026/short/vi/05b_VOICE_PRODUCTION.md) (`v3.0 Single-Stream`).
- **Quy mô:** `7` beat (`B01..B07`), `22` ID (`T01..T22`, `14/22` gắn Audio Tags = `63,6%`), **`237` tiếng**, ngoại suy `73,3s` raw + `~8s` dựng/màn cuối ≈ **`81,3s` (`1:21`, mục tiêu `60–90 s`)**. Tập trung trọn một cung hài–hồi hộp Cassim quên mật khẩu và dừng ở *cliffhanger* (`T22`), dẫn sang Long qua Related Video.
- **Kiểm định văn bản:** `check_voice_sync.py` `0` lỗi (`script_diff_count=0`), `strip_voice_tags.py` `0` lỗi, `check_narration.py --lang vi`: `27` câu, dài nhất `21` tiếng (`<= 25`, `NR-5 PASS`), `10/11` chỉ số `PASS` (`NR-2` `REVIEW`). Chưa có audio thật.

### 1c. Video ngắn lịch sử `aladdin-hanna-diyab-2026` (`short/vi` · `EPIC-049`)
- Được giữ nguyên hoàn toàn trong thư mục riêng ([`05_SCRIPT.md`](Videos/aladdin-hanna-diyab-2026/short/vi/05_SCRIPT.md) `v2.1` + bản dựng cũ `VP-036_vi` `v1.0` `88,10 s`), không bị ghi đè bởi trailer Ali Baba `v3.0`. Xem tiếp trạng thái tại [`EPIC-049C`](../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/incomplete/EPIC-049C_produce-and-measure.md).

---

## 2. Việc Cần Làm Tiếp Theo Trên PC (Theo Thứ Tự Gate & Quyền Duyệt của Owner)

### 2a. Ali Baba Long (`long/vi`) & Short Trailer (`short/vi`) — Chốt giọng đồng bộ
1. **Owner nghe đánh giá & chốt phương án giọng:**
   - Nghe lại các cảnh không đổi lời hoặc ghép nghe `long/vi/voice/`, so A/B `Trọng Nhân` vs `Tung Anh` nếu cần; kiểm tra độ duyên, nhịp `deadpan`, từ mượn (`server`, `cabin`, `flex`), tên riêng (`Morgiana`, `Cogia Houssain`, `Hanna Diyab`, `Antoine Galland`) và ranh giới `[NO-HUMOR ZONE]` (`T078`, `T127`, `T154`).
   - Owner chốt: **(a) Voice ID & thông số**, **(b) `K1` vs `K2`**, để dùng **cùng giọng người kể** cho cả bản Long `Rev 2.6` và Short Trailer `v3.0`.
2. **Gen/re-render & QC đầy đủ:**
   - Sau khi Owner chốt: gen các ID chưa có + re-render các take đổi ở `Rev 2.6` (`long/vi/voice/`) và tạo mới `22` take Short Trailer (`short/vi/voice/`), chạy Scribe STT + nghe kiểm `1×`, khóa timeline theo độ dài đo thật (`Long` ~11–12 phút; `Short` 60–90s).
3. **Hồ sơ chứng cứ trước `QG-5 PASS` & Tầng 6–8:**
   - Tải lưu `E-01..E-05` vào `Docs/Evidence/` và lập `02_SOURCE_DOSSIER.md` (cùng các tầng upstream cần thiết), đồng bộ tạo hình 2×4 và kiểm trên điện thoại.

### 2b. Aladdin (`short/vi` · `EPIC-049C`, nếu Owner vẫn muốn chạy song song)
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
