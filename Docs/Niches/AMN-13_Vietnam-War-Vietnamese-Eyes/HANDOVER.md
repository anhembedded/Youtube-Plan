# Handover Ngách `AMN-13` — *Where They Stood: Vietnam War*

- **Ngày cập nhật:** 2026-12-14
- **Mốc commit trên `main`:** *(đang cập nhật trên `main` với bản build `VP-039_en` `09:00` `cf6614ae10a3`)*
- **Tập hiện tại:** `EP-01` — *The Weapons of the Vietnam War Explained* ([`TRACKING.md`](Videos/weapons-of-the-vietnam-war-explained/TRACKING.md))
- **Trạng thái hiện hành:** **`🟡 Chờ Owner kiểm bản dựng `09:00` (`cf6614ae10a3`) & chốt 🔴 `HG-3`** (đã hoàn tất sửa `VA-51` SKS/tách nền `S14`, gỡ nhãn `Illustrative AI texture`, `S01` trọn khung `PPSh-41`, `S14` hết cắt chữ `111–124 s`, `S54` `0%` zoom, thêm `3.0 s` nghỉ cuối mọi chapter, build sạch `--workers 3` `0` FLAG, đồng bộ [`08_FINAL_QC.md`](Videos/weapons-of-the-vietnam-war-explained/long/en/08_FINAL_QC.md), [`Publish-Pack.md`](Videos/weapons-of-the-vietnam-war-explained/long/en/publish/Publish-Pack.md) `v1.4`, và `3` thumbnail `16:9` tại [`photo-set/`](Videos/weapons-of-the-vietnam-war-explained/long/en/publish/photo-set); còn tùy chọn thay 2 MP3 `T15`/`T19` `[slight firmly]` rồi `--audio-only`).

---

## 1. Lệnh Chạy Lại để Build `.mkv` & `.srt` từ `main` (`build/` được gitignore theo `D-028`)

Trên `main` đã có sẵn toàn bộ đầu vào của dự án Vidkit [`VP-039_en`](Videos/weapons-of-the-vietnam-war-explained/produce/VP-039_en/project.json) (`project.json`, `timeline.json`, `asset-register.md`, `plates/`, `assets/audio/T01..T95`, `assets/clips/VF-02..13`, `assets/images/VA-*`, nhạc/SFX). Vì thư mục `build/` không commit vào Git (`D-028`), chỉ cần chạy **1 lệnh PowerShell** sau từ root repo `c:\Users\hoang\Documents\Youtube-Plan` để xuất lại đúng file master `.mkv` + `.srt`:

```powershell
.\vidkit.cmd video-make "Docs\Niches\AMN-13_Vietnam-War-Vietnamese-Eyes\Videos\weapons-of-the-vietnam-war-explained\produce\VP-039_en" --quality final --workers 3
```

### Tùy chọn kiểm nhanh trước khi render (nếu cần sửa `timeline.json` / `plates/`):

```powershell
$vp39 = "Docs\Niches\AMN-13_Vietnam-War-Vietnamese-Eyes\Videos\weapons-of-the-vietnam-war-explained\produce\VP-039_en"
.\vidkit.cmd video-check $vp39
.\vidkit.cmd video-build $vp39 --lint-only
.\vidkit.cmd video-sound $vp39
```

### Lưu ý kỹ thuật khi chạy `vidkit` trên Windows:
1. **Đã mở khóa đa luồng (`--workers 3`, `EPIC-045C`):** Lỗi pickle `_mode.<locals>.<lambda>` trong `vidkit/core/impl/named_easings.py` đã được sửa bằng top-level classes; bản build `VP-039_en` (`15,780` khung `1080p`) với `--workers 3` (`h264_qsv`) chạy sạch trong `1363.89 s` (`~22m44s`, `0` FLAG).
2. **Kiểm tra toolchain (`video-doctor`):** Nếu chạy sang biến thể **Tiếng Việt (`vi/`)**, cần xử lý **`ENV-3 Pillow raqm: missing`** (cài `libraqm` / `fribidi` / `harfbuzz` DLLs trên Windows) trước khi render chữ tiếng Việt; bản `EN` hiện tại không bị ảnh hưởng.
3. **File xuất ra nằm tại** *(bản `--workers 3` `09:00` mới nhất — khớp `build-manifest.json`)*:
   - `Docs\Niches\AMN-13_Vietnam-War-Vietnamese-Eyes\Videos\weapons-of-the-vietnam-war-explained\produce\VP-039_en\build\weapons-of-the-vietnam-war-explained.mkv` (`109.29 MiB`, `539.77 s` / `09:00`, `sha256_12: cf6614ae10a3`, `-14.8 LUFS`, `-1.5 dBTP`, `0` C2PA)
   - `Docs\Niches\AMN-13_Vietnam-War-Vietnamese-Eyes\Videos\weapons-of-the-vietnam-war-explained\produce\VP-039_en\build\weapons-of-the-vietnam-war-explained.srt` (`137` cues, `sha256_12: 8b737cf47cec`, track `eng default=1 forced=0`)
4. **Build nhanh khi chỉ sửa 1 đoạn/thay giọng (`EP-01` & `EP-02+`):** Nếu chỉ thay `T15`/`T19` (`[slight firmly]`) không lệch độ dài cảnh, thêm cờ `--audio-only` vào lệnh trên để trộn lại âm thanh trong vài chục giây; khi sửa hình từng cảnh đơn lẻ từ `EP-02+`, bật `--scene-cache on --workers 3` (`VK-147`) và tách mini-project preview từng trường đoạn lúc chế tác.

---

## 2. Trạng thái Toàn Ngách & Việc Cần Làm Tiếp Theo

| Hạng mục | Trạng thái hiện tại | Hành động kế tiếp |
| :--- | :--- | :--- |
| **`EP-01` (`long/en`)** | `🟢 Built 09:00` · `🟡 Chờ HG-3` | 1) *(Tùy chọn)* Owner gen lại `T15` & `T19` (`[slight firmly]` trong [`05b_VOICE_PRODUCTION.md`](Videos/weapons-of-the-vietnam-war-explained/long/en/05b_VOICE_PRODUCTION.md)) đè `assets/audio/` rồi chạy `video-make --audio-only`; 2) Owner kiểm điện thoại (§4 [`08_FINAL_QC.md`](Videos/weapons-of-the-vietnam-war-explained/long/en/08_FINAL_QC.md)), chốt 1 thumbnail trong `photo-set/`, gắn URL thật của [`Episode-Research-Notes.md`](Videos/weapons-of-the-vietnam-war-explained/long/en/publish/Episode-Research-Notes.md) vào [`Publish-Pack.md`](Videos/weapons-of-the-vietnam-war-explained/long/en/publish/Publish-Pack.md), tải YouTube Unlisted/Public (`Modified or synthetic content = Yes`), và ghi số liệu vào [`Results.md`](Videos/weapons-of-the-vietnam-war-explained/Results.md). |
| **`EP-01` (`short/en` phễu `D-088`)** | `🟢 QG-5 PASS` (`12` câu, `1:08`) | Chờ Owner gen `12` file TTS (`short/en/05b_VOICE_PRODUCTION.md`), sau đó chạy Tầng 6–8 (`write-storyboard` $\rightarrow$ `review-preproduction` $\rightarrow$ `validate-production`) làm video ngắn kéo phễu sang bản dài. |
| **`EP-02` (*The Vietnam War Explained Through Its Major Battles*)** | `🟡 Topic Pool (#02)` | Sau khi `EP-01 HG-3` xong (hoặc chạy song song theo [`D-215`](../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md)), mở `init_video.py` cho `EP-02` (Pillar 02 — *Battle Encyclopedia & Timeline*, kèm Remotion map + footage Tầng 2 theo [`D-216`](../../Decisions/D-216_amn13-mandatory-archival-footage-discovery.md)). |
| **[`EPIC-045`](../../../Tasks/epics/EPIC-045_amn13-ep01-post-mortem-rules-and-vidkit-fixes/README.md) — Hậu kiểm Rule & `vidkit`** | `🟡 In progress` (`3/4` Done) | Đã xong [045A](../../../Tasks/epics/EPIC-045_amn13-ep01-post-mortem-rules-and-vidkit-fixes/completed/EPIC-045A_amn13-subtitle-orthography-and-editorial-plate-rules.md), [045C](../../../Tasks/epics/EPIC-045_amn13-ep01-post-mortem-rules-and-vidkit-fixes/completed/EPIC-045C_vidkit-picklable-easings-and-raqm-check.md), [045D](../../../Tasks/epics/EPIC-045_amn13-ep01-post-mortem-rules-and-vidkit-fixes/completed/EPIC-045D_check-docs-8layer-publish-pack-path.md); còn [045B](../../../Tasks/epics/EPIC-045_amn13-ep01-post-mortem-rules-and-vidkit-fixes/incomplete/EPIC-045B_amn13-promote-ep01-visual-patterns-to-best-practice.md) (`Blocked`, chờ `EP-01 HG-3` ký duyệt để lưu mẫu vào `Best-Practice-Visuals/`). |

---

## 3. Ràng buộc Workspace (Git)
- Các task cũ `TASK-027..029` và gói `EP-01` đều đã hợp nhất về `main` tại `b4177f76`.
- Khi làm `AMN-13` trên `main` hoặc worktree mới (`D-173`), tránh dùng `git add -A` nếu working tree đang có file làm dở của ngách khác (`AMN-15` / `EPIC-042`); luôn `git add` đích danh thư mục `AMN-13` và `Docs/Status.md`.
