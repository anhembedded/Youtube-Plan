# D-155 — Chọn Phương án A (`HTML5 + SVG + GSAP + Playwright`) làm engine đồ họa động overlay cho `vidkit` (`PRO-007`)

- **Ngày:** 2026-11-24
- **Trạng thái:** Superseded by [D-171](D-171_pro009-remotion-supplementary-motion-engine.md) (`2026-11-29` — nguyên bản `Accepted` ngày `2026-11-24`, *`"cài mọi thứ bạn cần đi"`*). Thư mục pilot `tools/motion-overlay/` đã được Owner duyệt gỡ ngày `2026-11-29` để thống nhất một bộ dựng đồ họa động duy nhất qua `tools/vidkit/remotion/` (`D-171`, `D-174`).
- **Nguồn:** [PRO-007](../../Tasks/proposal/PRO-007.md) và [EPIC-021E](../../Tasks/epics/EPIC-021_vidkit-ep2-retrospective-and-motion-pipeline/completed/EPIC-021E_pro007-html-gsap-motion-pilot.md).

## 1. Quyết định
1. Chấp thuận **Phương án A** của [PRO-007](../../Tasks/proposal/PRO-007.md): cài đặt `Node.js` (LTS), `playwright` (Chromium headless) và `gsap` (MIT) để xuất chuỗi khung hình `RGBA` trong suốt (1920×1080 @ 30fps) ghép nổi lên tư liệu phim/ảnh nền thật trong `vidkit` (`FX-17` + `FX-01`/`FX-02` `transparent: true`, `D-154`).
2. Giữ nguyên `tools/vidkit/` làm tầng lõi cho voice/SRT, trộn âm thanh (`-14 LUFS`), bản đồ `FX-08`, kiểm lint và xuất `build-manifest.json`.
3. Thực thi thí điểm đầu tiên trên 2 cảnh `S13` (*7 Streams -> 5 Camps*) và `S33` (*18:00–06:00 Curfew Clock*) của `VP-016_en` trong `EPIC-021E` trước khi mở rộng sang Tập 3+.
