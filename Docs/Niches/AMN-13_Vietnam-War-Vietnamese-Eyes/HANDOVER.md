# Handover Ngách `AMN-13` — *Where They Stood: Vietnam War*

- **Ngày cập nhật:** 2026-12-13
- **Mốc commit trên `main`:** `b4177f76` (đã merge thẳng từ `codex/amn13-ep01-art-direction` và push lên `origin/main`)
- **Tập hiện tại:** `EP-01` — *The Weapons of the Vietnam War Explained* ([`TRACKING.md`](Videos/weapons-of-the-vietnam-war-explained/TRACKING.md))
- **Trạng thái hiện hành:** **`🟡 Chờ Owner duyệt 🔴 HG-3`** (đã dựng xong master `VP-039_en` `1080p` `8:46`, kiểm sạch `44/44` contact sheets, viết [`08_FINAL_QC.md`](Videos/weapons-of-the-vietnam-war-explained/long/en/08_FINAL_QC.md), [`Publish-Pack.md`](Videos/weapons-of-the-vietnam-war-explained/long/en/publish/Publish-Pack.md), và `3` thumbnail `16:9` tại [`photo-set/`](Videos/weapons-of-the-vietnam-war-explained/long/en/publish/photo-set)).

---

## 1. Lệnh Chạy Lại để Build `.mkv` & `.srt` từ `main` (`build/` được gitignore theo `D-028`)

Trên `main` đã có sẵn toàn bộ đầu vào của dự án Vidkit [`VP-039_en`](Videos/weapons-of-the-vietnam-war-explained/produce/VP-039_en/project.json) (`project.json`, `timeline.json`, `asset-register.md`, `plates/`, `assets/audio/T01..T95`, `assets/clips/VF-02..13`, `assets/images/VA-*`, nhạc/SFX). Vì thư mục `build/` không commit vào Git (`D-028`), chỉ cần chạy **1 lệnh PowerShell** sau từ root repo `c:\Users\hoang\Documents\Youtube-Plan` để xuất lại đúng file master `.mkv` + `.srt`:

```powershell
.\vidkit.cmd video-make "Docs\Niches\AMN-13_Vietnam-War-Vietnamese-Eyes\Videos\weapons-of-the-vietnam-war-explained\produce\VP-039_en" --quality final --workers 1
```

### Tùy chọn kiểm nhanh trước khi render (nếu cần sửa `timeline.json` / `plates/`):

```powershell
$vp39 = "Docs\Niches\AMN-13_Vietnam-War-Vietnamese-Eyes\Videos\weapons-of-the-vietnam-war-explained\produce\VP-039_en"
.\vidkit.cmd video-check $vp39
.\vidkit.cmd video-build $vp39 --lint-only
.\vidkit.cmd video-sound $vp39
```

### Lưu ý kỹ thuật bắt buộc khi chạy `vidkit` trên Windows:
1. **Giữ cờ `--workers 1`:** Timeline có easing `"out_cubic"` (`ov-s05-print`, `ov-s07-print`, `ov-s23-a/b`, `ov-s24-gun`, `ov-s51-p3`). Hàm `_mode.<locals>.<lambda>` trong `vidkit/core/impl/named_easings.py` là closure không pickle được qua đa luồng Windows; chạy mặc định nhiều worker sẽ báo lỗi `Can't get local object '_mode.<locals>.<lambda>'`. Với `--workers 1` + `h264_nvenc`, build full `526.0 s` (`15,780` khung) chạy khoảng ~`18–24 phút`.
2. **Kiểm tra toolchain (`video-doctor`):** Nếu chạy sang biến thể **Tiếng Việt (`vi/`)**, cần xử lý **`ENV-3 Pillow raqm: missing`** (cài `libraqm` / `fribidi` / `harfbuzz` DLLs trên Windows) trước khi render chữ tiếng Việt; bản `EN` hiện tại không bị ảnh hưởng.
3. **File xuất ra nằm tại:**
   - `Docs\Niches\AMN-13_Vietnam-War-Vietnamese-Eyes\Videos\weapons-of-the-vietnam-war-explained\produce\VP-039_en\build\weapons-of-the-vietnam-war-explained.mkv` (`171.26 MiB`, `-14.8 LUFS`, `-1.7 dBTP`, `0` C2PA)
   - `Docs\Niches\AMN-13_Vietnam-War-Vietnamese-Eyes\Videos\weapons-of-the-vietnam-war-explained\produce\VP-039_en\build\weapons-of-the-vietnam-war-explained.srt` (`137` cues, track `eng default=1 forced=0`)

---

## 2. Trạng thái Toàn Ngách & Việc Cần Làm Tiếp Theo

| Hạng mục | Trạng thái hiện tại | Hành động kế tiếp |
| :--- | :--- | :--- |
| **`EP-01` (`long/en`)** | `🟢 Master Built` · `🟡 Chờ HG-3` | Owner kiểm điện thoại (§4 [`08_FINAL_QC.md`](Videos/weapons-of-the-vietnam-war-explained/long/en/08_FINAL_QC.md)), chốt 1 thumbnail trong `photo-set/`, gắn URL thật của [`Episode-Research-Notes.md`](Videos/weapons-of-the-vietnam-war-explained/long/en/publish/Episode-Research-Notes.md) vào [`Publish-Pack.md`](Videos/weapons-of-the-vietnam-war-explained/long/en/publish/Publish-Pack.md), tải YouTube Unlisted/Public (`Modified or synthetic content = Yes`), và ghi số liệu vào [`Results.md`](Videos/weapons-of-the-vietnam-war-explained/Results.md). |
| **`EP-01` (`short/en` phễu `D-088`)** | `🟢 QG-5 PASS` (`12` câu, `1:08`) | Chờ Owner gen `12` file TTS (`short/en/05b_VOICE_PRODUCTION.md`), sau đó chạy Tầng 6–8 (`write-storyboard` $\rightarrow$ `review-preproduction` $\rightarrow$ `validate-production`) làm video ngắn kéo phễu sang bản dài. |
| **`EP-02` (*The Vietnam War Explained Through Its Major Battles*)** | `🟡 Topic Pool (#02)` | Sau khi `EP-01 HG-3` xong (hoặc chạy song song theo [`D-215`](../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md)), mở `init_video.py` cho `EP-02` (Pillar 02 — *Battle Encyclopedia & Timeline*, kèm Remotion map + footage Tầng 2 theo [`D-216`](../../Decisions/D-216_amn13-mandatory-archival-footage-discovery.md)). |
| **[`EPIC-045`](../../../Tasks/epics/EPIC-045_amn13-ep01-post-mortem-rules-and-vidkit-fixes/README.md) — Hậu kiểm Rule & `vidkit`** | `🔵 Planned` (`0/4`) | Làm sau khi rảnh (trước khi vào sản xuất sâu `EP-02`): [045A](../../../Tasks/epics/EPIC-045_amn13-ep01-post-mortem-rules-and-vidkit-fixes/incomplete/EPIC-045A_amn13-subtitle-orthography-and-editorial-plate-rules.md) (rule `.srt` & plate `FX-01`, `Ready`), [045C](../../../Tasks/epics/EPIC-045_amn13-ep01-post-mortem-rules-and-vidkit-fixes/incomplete/EPIC-045C_vidkit-picklable-easings-and-raqm-check.md) (sửa closure `named_easings.py` & kiểm `libraqm`, `Ready`), [045D](../../../Tasks/epics/EPIC-045_amn13-ep01-post-mortem-rules-and-vidkit-fixes/incomplete/EPIC-045D_check-docs-8layer-publish-pack-path.md) (`check_docs` hỗ trợ `long/<lang>/publish/`, `Ready`), và [045B](../../../Tasks/epics/EPIC-045_amn13-ep01-post-mortem-rules-and-vidkit-fixes/incomplete/EPIC-045B_amn13-promote-ep01-visual-patterns-to-best-practice.md) (lưu mẫu vào `Best-Practice-Visuals/`, `Blocked` chờ `EP-01 HG-3`). |

---

## 3. Ràng buộc Workspace (Git)
- Các task cũ `TASK-027..029` và gói `EP-01` đều đã hợp nhất về `main` tại `b4177f76`.
- Khi làm `AMN-13` trên `main` hoặc worktree mới (`D-173`), tránh dùng `git add -A` nếu working tree đang có file làm dở của ngách khác (`AMN-15` / `EPIC-042`); luôn `git add` đích danh thư mục `AMN-13` và `Docs/Status.md`.
