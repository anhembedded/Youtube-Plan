# 08 — Final QC · The Fence Around the Village (EN Long)

<!-- SCHEMA: FINAL_QC_V1 -->
- **Project:** `produce/VP-016_en/`
- **Rendered File:** `produce/VP-016_en/build/the-fence-around-the-village.mp4`
- **Date:** 2026-11-23
- **Duration:** `426.77 s` (`7m 06.8s`, 12,803 frames @ 30 fps, `1920x1080`)
- **Owner Gate (`HG-3`):** 🟡 Pending owner phone check

## 1. Automated Technical Checks (`vidkit` + `ffprobe`)

| Check | Target | Measured (`VP-016_en`) | Status |
| :--- | :--- | :--- | :--- |
| `AU-1` Integrated Loudness | `-14.0 ± 1.0 LUFS` | `-14.4 LUFS` | PASS |
| `AU-2` True Peak | `<= -1.0 dBTP` | `-1.4 dBTP` | PASS |
| `AU-3` Loudness Range | Info | `3.9 LU` | INFO |
| `AU-4` Unintended Silence in Speech | None `>= 0.8 s` | `425.7-426.7` (end tail fade only) | PASS |
| `AU-5` First Speech Start | `<= 0.5 s` | `0.00 s` | PASS |
| `VI-1` Black Frames `>= 0.1 s` | `none` | `none` | PASS |
| `VI-2` Frozen Picture `>= 1.5 s` | `none` | `none` | PASS |
| `VI-3` Flash Screening | No `>3` opposing luma swings/s | `windows=none` | PASS |
| `MO-10` Longest Near-Static Run | Review (`<= 15s` on key detail) | `287 s, 15 s` (`S41` Vĩnh Long diagram) | REVIEW (OK) |
| `c2pa` / AI Metadata | Zero `c2pa` tags | `ffprobe` confirms zero `c2pa` tags (`160,880,024` bytes / `153.43 MiB`, `sha256_12: d2f4d2c675b2`, `3,015,793 bps`) | PASS |
| `video-check` & `--lint-only` | 0 errors, 0 lint warnings | `complete`, `0` warnings | PASS |

## 2. Visual & Editorial Self-Audit (`review-video`)

- **Audio (`BGM-22` +3 dB continuous + `BGM-11` outro + 4 SFX):** `BGM-22` (`BGM-22_solemn-cinema-strings.mp3`, `240.04 s`) runs continuously from `0:00` (`SC-1`, `until: 398.5`, `fade: [0.8, 2.5]`, `below_db: 3`) past the `6:29` retrospective with zero mid-story resets, then **`BGM-11`** (`BGM-11_reflective-end.mp3`, `30.0 s`, `below_db: 3`, `fade: [1.5, 3.5]`) takes over cleanly at `SC-21` (`S54` *Episode 3 · Next* $\rightarrow$ `S55` *Selected Sources*, `mean -20.0 dB` on `407–422 s` tail); `SFX-12`, `SFX-25`, `SFX-28`, `SFX-44` verified in mix.
- **Full-Screen Maps & Crisp Borders:** All 5 `FX-08` maps (`S08, S11, S32, S39, S50`) use `fill: true`, `label_scale: 1.4`, `descend_from`, animated `tracks`/`route_span`, timed `zones`, and `draw_dashed_border` crisp international boundaries.
- **Clean Archival Visuals (Redundant `FX-07` Removed):** Per Owner review, all spoken-summary `FX-07` text boxes were removed so archival footage/photos and full-screen maps carry visuals cleanly alongside captions; concise metadata/datelines (`FX-09`, `FX-20`, `FX-24`, `FX-29`, `FX-19`) and 6 bespoke `GFX-*` diagrams (`0` blank `#0F1216` slides; darkened archival underlays on diagrams) remain crisp across inspected contact sheets (`sheet_01, 12, 18, 28`) and sample frames.
- **Rights & Clip Ranges:** All forbidden assets (`VA-32`, `VA-34a/b`, `VA-33`, `VA-25i`, `VA-25f/g`, `VA-24i` rifle drill) excluded. `VA-24c` stops strictly before `CHƠN-THÀNH`; `VA-24e` excludes clappers and white flash; `VA-24g` keeps clean `00:06–00:11.5`.

## 3. Owner Phone Check (`HG-3` — Open for Owner)

- [ ] Watch `produce/VP-016_en/build/the-fence-around-the-village.mp4` on a **phone** (not desktop) at normal viewing distance.
- [ ] **Audio clarity (`AU-7`, `AU-8`):** Check Vietnamese proper-noun pronunciation (*Long An, Xóm Huế, Củ Chi, Bến Cát, Bến Tượng, Huỳnh Thị Liêm, Đỗ Mậu, Ba Xuyên, Thừa Thiên, Tân Thành, Cà Mau, Kiến Hòa, Lương Phú A, Vĩnh Long, Ngô Đình Diệm, Phạm Đức Thuận*), `S02` `SFX-12` hit, `S40` `SFX-44` stream ambience, `BGM-22` + `BGM-11` outro crossfade (`6:40.6`) balance on phone speaker.
- [ ] **Mobile readability (`TX-7`):** Confirm subtitles, concise datelines/titles (`FX-09`, `FX-20`, `FX-24`, `FX-29`), `FX-08` maps, and 6 `GFX-*` diagrams read clearly on phone screen.
- [ ] **Owner `HG-3` sign-off:** Approve or request targeted re-render before any upload.
