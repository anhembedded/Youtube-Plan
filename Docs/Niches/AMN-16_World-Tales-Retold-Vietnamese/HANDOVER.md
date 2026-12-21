# Handover Ngách `AMN-16` — *World Tales Retold (Tiếng Việt)*

- **Cập nhật 2026-12-22.** Việc đang dở: giọng mới cho đoạn 35 giây của *Làm Đĩ* (`VP-098`). Chi tiết và bước tiếp ở [bàn giao](../../../.agents/HANDOVER.md) và [theo dõi video](Videos/lam-di-vu-trong-phung/TRACKING.md). Đã gen 10 câu bằng Dam (dẫn), Trinh (Huyền), Huong (mẹ) và dựng lại bản 45,6 s; chờ owner nghe duyệt.
- **Cập nhật 2026-12-21 (dọn cấu trúc, [D-244](../../Decisions/D-244_amn16-consolidation-newest-rule-wins.md)).** Đọc [Niche.md](Niche.md) trước. Luật gộp về `rules/00..03`, cổng là Cổng 0–6. Series *Làm Đĩ* ở [Videos/lam-di-vu-trong-phung](Videos/lam-di-vu-trong-phung/01_EDITORIAL_DIRECTION.md) (tiền sản xuất). Các mục bên dưới là trạng thái ngày 2026-12-17, **chưa được kiểm lại**.
- **Cập nhật 2026-12-17.** Đã dựng Rev 3 Final Full HD từ [timeline JSON của VP-046_vi](Videos/ali-baba-forty-thieves-2026/produce/VP-046_vi/README.md). [MP4 duyệt 540 × 960](Videos/ali-baba-forty-thieves-2026/short/vi/preview/rev3/Rev3-art-review-80s.mp4) lưu bước đối chiếu trước khi dựng JSON.
- **Branch làm việc:** `main` (đã hợp nhất với worktree `codex/amn16-ali-baba-short` theo chỉ đạo trực tiếp của Owner; làm tiếp trên `main` hoặc tách worktree mới theo [D-173](../../Decisions/D-173_per-niche-git-worktree-production.md) khi cần dựng song song)
- **Các đầu việc đang mở:**
  1. **Ali Baba Short · `VP-046_vi`:** **`🟢 PASS (QG-7)` / `🟢 ĐÃ DUYỆT HG-2` → Chờ Owner `🔴 HG-3`** · [Báo cáo QC cuối `08_FINAL_QC.md`](Videos/ali-baba-forty-thieves-2026/short/vi/08_FINAL_QC.md) · [Gói xuất bản `Publish-Pack.md`](Videos/ali-baba-forty-thieves-2026/short/vi/publish/Publish-Pack.md) · [Báo cáo QG-7](Videos/ali-baba-forty-thieves-2026/short/07_REVIEW_REPORT.md) · [Trang duyệt](Videos/ali-baba-forty-thieves-2026/short/vi/06_VISUAL_STORYBOARD_review.html).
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

### 2a. Ali Baba Short · bước kế tiếp (`🔴 HG-3` kiểm điện thoại & đăng)
1. **Owner kiểm thực tế trên điện thoại (`🔴 HG-3` trong [`08_FINAL_QC.md` §4–§5](Videos/ali-baba-forty-thieves-2026/short/vi/08_FINAL_QC.md)):** xem tệp local `Videos/ali-baba-forty-thieves-2026/produce/VP-046_vi/build/ali-baba-forty-thieves-2026-trailer-cassim.mkv` (`27,5 MiB`, `sha256_12: a33bde3a7e68`), kiểm `S02A`/`S02B`/`S08A`/`S08B` sạch lỗi ghép đầu và chỉ còn `1` dòng phụ đề burn-in (`0` track phụ đề nhúng trong `.mkv`), độ nét ảnh `459×816` khi phóng, vùng che UI Shorts/Reels (`subtitles_portrait.bottom: 0.725`, CTA `top: 0.635`) và nghe loa ngoài điện thoại `1×`. *(Lưu ý: `rule/bo-overlay-minh-hoa-ai-20261217` vừa merge vào `main` quy định bỏ overlay `"Minh họa do AI vẽ"` trên khung; riêng `VP-046_vi` hiện vẫn còn dòng này vì đã render theo `HG-2` cũ — Owner chốt giữ nguyên để đăng hay gỡ overlay & render lại).*
2. **Chốt các điểm hành chính trước khi bấm đăng ([`Publish-Pack.md`](Videos/ali-baba-forty-thieves-2026/short/vi/publish/Publish-Pack.md)):** chọn Tiêu đề & Cover dọc (`1..3`), chốt tên kênh thử nghiệm (`Pilot-Brief.md §3`), bổ sung tên công cụ tạo `bgm-nhac-goc.mp3` vào `Ho-so-ban-quyen.md` và xác nhận điều khoản thương mại công cụ vẽ ảnh trước khi công khai (`Altered content = Yes`, `Not Made for Kids`).
3. **Sau khi Owner ký `🔴 HG-3`:** Owner tự tải lên YouTube Shorts & Facebook Reels (`D-046`), sau đó chuyển sang hoàn thiện bản dài `long/vi` (`Rev 2.6`) để gắn `Related Video` thật.

### 2b. Ali Baba Long (`long/vi` `Rev 2.6` — Bản dài cần duyệt trước khi sản xuất Short)
- Dùng **cùng giọng người kể đã khóa (`Trọng Nhân`, `suTVCcP9E3x5q1uX2iMu`)** chốt lại `K1` vs `K2` cho 6 câu thoại ngắn của bản dài, gen các ID thiếu + re-render các ID đổi payload ở `Rev 2.6`; tải lưu `E-02..E-05` vào `Docs/Evidence/` và thiết kế Tầng 6 bản dài theo chuẩn Motion-Comic `CH-8`.

### 2c. Aladdin (`short/vi` · `EPIC-049C`, giữ làm lịch sử)
- Quyết định giữ nguyên `VP-036_vi` (`88,10 s`) để test đăng nhanh hay tạm dừng `Aladdin` để dồn lực cho `Ali Baba` Long + Short Trailer theo định hướng kể chuyện mới.

---

## Resume

- **Sửa theo review 2026-12-17.** [AX15](Videos/ali-baba-forty-thieves-2026/short/vi/images/AX15_rev3.jpg) cho thấy rõ một cánh tay nối từ vai đến bàn tay áp đá. Tay còn lại khuất sau thân. Đã cập nhật S15 và đầu S16 trong MP4 duyệt.
- **Kết quả:** [Rev 3 Full HD](Videos/ali-baba-forty-thieves-2026/produce/VP-046_vi/README.md) đã dựng từ 31 trạng thái của 7 trang trong VidKit, có 2.421 khung và 37 cue âm trùng mốc Rev 2. Lint và kiểm giải mã MKV đã qua.
- **Còn mở:** Owner duyệt bản MKV có tiếng và độ nét ở Full HD. QG-7, HG-2 và HG-3 của Rev 3 còn mở. [Hồ sơ ảnh](Videos/ali-baba-forty-thieves-2026/short/vi/preview/rev3/Rev3-art-register.json) ghi pixel gốc và hash.
- **Bước tiếp:** [Review Rev 3 ở 1 fps](Videos/ali-baba-forty-thieves-2026/short/vi/08_REV3_FRAME_REVIEW.md) đã xem 81 khung. Đã sửa nhịp mở quy mô S04, lùi máy để đọc đống bao ở S07–S08 và mở toàn khung kỵ mã ở S14. Owner xem bản MKV Final trên điện thoại.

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
