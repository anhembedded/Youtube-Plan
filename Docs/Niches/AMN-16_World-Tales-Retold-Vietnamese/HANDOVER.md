# Handover Ngách `AMN-16` — *World Tales Retold (Tiếng Việt)*

- **Cập nhật 2026-12-17.** Owner bác bản nối tranh đơn và yêu cầu học ý đồ đạo diễn của Pilot 01. Đã cập nhật CH-8 và dựng lại bốn trang truyện. [Bản mới](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD.md) là bản duyệt 9:16, 12 shot, kế hoạch 44,44 s từ 14 WAV. Bộ 22 WAV nguồn còn trong [hồ sơ giọng](Videos/ali-baba-forty-thieves-2026/short/vi/05b_VOICE_PRODUCTION.md).
- **Quy chuẩn QC.** CH-8 giữ hướng dàn trang Pilot 01 và bổ sung [Visual QA cùng quy trình QC](Channel/Visual-Storytelling-Direction.md#6-kiểm-duyệt-ảnh-ai-sau-khi-gen-10-tiêu-chí-visual-qa--kế-thừa-amn-15-zup-01-4) từ commit 0ea26856.
- **Nhánh sản xuất.** Worktree AMN-16 trên nhánh codex/amn16-ali-baba-short theo [D-173](../../Decisions/D-173_per-niche-git-worktree-production.md).
- **Các đầu việc đang mở:**
  1. **Ali Baba Short · VP-046_vi.** [Storyboard mới](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD.md) · [Trang duyệt](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD_review.html) · [Thiết kế âm](Videos/ali-baba-forty-thieves-2026/short/vi/06b_AUDIO_DESIGN.md) · [Bộ ảnh duyệt](Videos/ali-baba-forty-thieves-2026/short/vi/Image-Prompts-Trailer-Motion-Comic.md).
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
   - Trên đĩa có `127/182` `.wav` Rev 2.3 (`38,98 MiB`). Theo `05b §5a`, có **`30` ID đổi payload ở Rev 2.6** so với Rev 2.5 (`25` trong số đó từng có file ở Rev 2.3), cộng thêm các ID đổi từ Rev 2.3 → 2.5 và các ID chưa gen (`T013..035`, `T083..109`, `T160..164`) sẽ tạo hoặc thu lại sau khi hoàn tất Short; `T174..T182` ngừng dùng.
   - *Lưu ý về `build/` (gitignored):* các MP3 ghép sẵn và 10 tệp `Tung Anh` không qua Git. Tài khoản ElevenLabs sau đợt Rev 2.3: dùng `29.465 / 131.000` credits (còn `101.535` credits).

### 1b. Ali Baba Short · bản duyệt storyboard

- **Căn cứ.** [Bảng rule AMN-16](Workflow/Bang-Rule-AMN16-van-tat.md) quy định Short 30–45 s, đợi bản dài duyệt trước sản xuất. Lần này chuẩn bị storyboard và ảnh theo yêu cầu Owner.
- **Thời lượng.** [Storyboard](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD.md) lấy 14 WAV nguyên câu, tổng 39,92 s, dự kiến 44,44 s khi thêm nghỉ, nối cảnh và CTA. Giọng Trọng Nhân K1 theo hồ sơ giọng.
- **Đạo diễn.** [CH-8 §2a](Channel/Visual-Storytelling-Direction.md#2a-ngôn-ngữ-trang-truyện-và-thứ-tự-điểm-nhìn) ghi cách Pilot 01 dùng ô chủ, ô chen, phản ứng và reset. Ali Baba áp dụng trên bốn trang, giữ điểm nhìn và cue âm trước khi chọn FX.
- **Mạch mới.** Mở ở cửa hang đã đóng. Hồi tưởng cho thấy cánh cửa từng mở. Trở lại cùng góc ở đoạn gọi sai, cho khán giả đọc nét mặt trong lúc cửa im. Tiếng vó dẫn mắt ra ngoài rồi trở vào chỗ Cassim. Giữ kết cục cho bản dài.
- **Bản chạy thử.** [MP4 dọc 44,44 s](Videos/ali-baba-forty-thieves-2026/short/vi/preview/ali-baba-comic-pages-44s.mp4), 540 × 960, 30 fps, đã giải mã được đủ. Cùng audio với bản trước. Bố cục mới có ô giữ, ô chen, trạng thái chờ và reset để duyệt.
- **Hình duyệt.** [Bộ ảnh](Videos/ali-baba-forty-thieves-2026/short/vi/Image-Prompts-Trailer-Motion-Comic.md) có tờ mẫu Cassim, ba tờ truyện, 12 ảnh đã cắt và trang duyệt có khung cho từng shot.

### 1c. Video ngắn lịch sử `aladdin-hanna-diyab-2026` (`short/vi` · `EPIC-049`)
- Được giữ nguyên hoàn toàn trong thư mục riêng ([`05_SCRIPT.md`](Videos/aladdin-hanna-diyab-2026/short/vi/05_SCRIPT.md) `v2.1` + bản dựng cũ `VP-036_vi` `v1.0` `88,10 s`), không bị ghi đè bởi trailer Ali Baba `v3.0`. Xem tiếp trạng thái tại [`EPIC-049C`](../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/incomplete/EPIC-049C_produce-and-measure.md).

---

## 2. Việc Cần Làm Tiếp Theo Trên PC (Theo Thứ Tự Gate & Quyền Duyệt của Owner)

### 2a. Ali Baba Short · bước kế tiếp

1. **Owner duyệt** [trang storyboard](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD_review.html), nhất là móc mở, lần cửa không mở, giọng và điểm cắt kết.
2. **Sau khi bản dài được duyệt**, chốt nguồn hình đủ nét, tên và URL kênh, nhạc gốc, CTA và related video. Chạy Visual QA trên ảnh sản xuất, QC animatic 2–3 fps, đo âm và ghi SHA-256 theo CH-8. Chạy QG-7 độc lập, trình HG-2 rồi dựng và kiểm HG-3.

### 2b. Ali Baba Long (`long/vi` `Rev 2.6` — Bản dài cần duyệt trước khi sản xuất Short)
- Dùng **cùng giọng người kể đã khóa (`Trọng Nhân`, `suTVCcP9E3x5q1uX2iMu`)** chốt lại `K1` vs `K2` cho 6 câu thoại ngắn của bản dài, gen các ID thiếu + re-render các ID đổi payload ở `Rev 2.6`; tải lưu `E-02..E-05` vào `Docs/Evidence/` và thiết kế Tầng 6 bản dài theo chuẩn Motion-Comic `CH-8`.

### 2c. Aladdin (`short/vi` · `EPIC-049C`, giữ làm lịch sử)
- Quyết định giữ nguyên `VP-036_vi` (`88,10 s`) để test đăng nhanh hay tạm dừng `Aladdin` để dồn lực cho `Ali Baba` Long + Short Trailer theo định hướng kể chuyện mới.

---

## Resume

- **Fact · Kết quả đã kiểm.** [Storyboard 12 shot](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD.md) đi cùng [bộ ảnh duyệt](Videos/ali-baba-forty-thieves-2026/short/vi/Image-Prompts-Trailer-Motion-Comic.md). Kế hoạch 44,44 s có căn cứ từ 14 WAV đã đo.
- **Open question · Tiêu chí còn mở.** Owner duyệt bố cục và thứ tự nhìn trên bốn trang, diễn xuất và mạch. Kiểm độc lập QG-7, chất lượng ảnh full HD, tên kênh, nhạc gốc và đích CTA còn mở.
- **Blocker.** Sản xuất bản Short phát hành đợi bản dài được duyệt theo [bảng rule](Workflow/Bang-Rule-AMN16-van-tat.md).
- **Next.** Xử lý nhận xét theo shot rồi khóa hình, giọng và phụ đề cho bản dựng khi đủ điều kiện.

## 3. Hướng Dẫn Nhanh & Kiểm Định Trước Commit

```powershell
git worktree list
git status --short --branch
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
