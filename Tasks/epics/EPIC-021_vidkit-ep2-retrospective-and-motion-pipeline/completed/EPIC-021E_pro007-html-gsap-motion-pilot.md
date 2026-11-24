# EPIC-021E — Thí điểm `PRO-007` đồ họa động HTML5/SVG/GSAP trên cảnh `S13` và `S33` Tập 2

**Status:** ✅ Done (2026-11-24)
**Task type:** Execution
**Reasoning demand:** Medium — Tạo 2 template động chuẩn bảng màu *Battlefield Bronze* xuất overlay RGBA ghép lên footage `VA-24f`/`VA-17d` qua `vidkit` (`EPIC-021C`).
**Readiness:** Ready — Owner đã duyệt Phương án A của [PRO-007](../../../../Tasks/proposal/PRO-007.md) ([D-155](../../../../Docs/Decisions/D-155_pro007-html5-svg-gsap-playwright-motion-overlay.md)) và `EPIC-021C` đã hoàn thành.
**Source:** [PRO-007](../../../../Tasks/proposal/PRO-007.md) & phản hồi Owner ngày 2026-11-23 (*"để tụi nó hiện trên video hay hình đi, đừng để nền xanh nhỉ?"*).
**Risk:** 🔴 — Thêm bộ công cụ ngoài (`Node.js` + `Playwright`) thuộc quyết định chủ dự án và có rủi ro lệch font/tỉ lệ nếu không khớp `Composition` `1920x1080`.
**Size:** M — Thiết lập bộ xuất 2 cảnh mẫu `S13` (*7 Streams -> 5 Camps*) và `S33` (*Đồng hồ giới nghiêm 18:00–06:00*) + ghép thử `video-scene`.
**Epic:** [EPIC-021](../README.md)
**Gate:** De-risk
**Depends on:** [PRO-007](../../../../Tasks/proposal/PRO-007.md) (Owner duyệt), [EPIC-021C](../completed/EPIC-021C_vidkit-alpha-overlay-and-map-hud-lint.md).

---

## 1. Context and problem

### 1.1 Context
`PRO-007` đề xuất tách riêng phần đồ họa giải thích có animation phức tạp sang engine HTML5/SVG/GSAP + Playwright (nền trong suốt RGBA) để ghép lên phim lưu trữ thật trong `vidkit`. Trước khi áp dụng đại trà cho Tập 3+, cần chạy thí điểm nhỏ nhất đúng 2 cảnh `S13` và `S33` của Tập 2 để Owner kiểm tra trực tiếp chất lượng trên video thật.

### 1.2 Core problems (`PRB-1`..`PRB-3`)
Xem `PRB-1`, `PRB-2`, `PRB-3` tại [PRO-007](../../../../Tasks/proposal/PRO-007.md#1-problem-and-evidence).

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Tasks/proposal/PRO-007.md` | `#2`–`#5` (`#L19-L56`) | Authoritative | `Proposed` — chờ Owner duyệt |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/produce/VP-016_en/scenes.json` | Cảnh `SC-5` (`S13`) và `SC-13` (`S33`) | Reference | Khóa `VP-016_en` |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/03_STYLE_GUIDE.md` | `#1.1` Bảng màu *Battlefield Bronze* | Authoritative | Phiên bản hiện hành |

### 1.4 Scope
- **In-scope:** Dựng bộ render HTML5/SVG/GSAP + Playwright (nếu Owner duyệt Phương án A của `PRO-007`) xuất chuỗi PNG trong suốt (hoặc clip alpha) cho đúng 2 cảnh `S13` (*7 Streams -> 5 Camps*) và `S33` (*18:00–06:00 Curfew Clock*), lồng trên clip `VA-24f`/`VA-17d` bằng cơ chế `RGBA` của `EPIC-021C`, xuất 2 đoạn clip mẫu để Owner duyệt.
- **Out-of-scope:** Không thay đổi luồng `vidkit` lõi (`audio`, `subtitles`, `FX-08`, `qa`); không chuyển đổi toàn bộ 6 sơ đồ của Tập 2 trước khi Owner xem thử mẫu.
- **Invariants to preserve:** Tuyệt đối giữ nguyên bảng màu `#0F1216`/`#F2EFE6`/`#D6A84E`, font `BeVietnamPro` & `SourceSerif4`, vùng an toàn phụ đề (`bottom: 0.89`), và 0 thay đổi lên bản `.mp4` Tập 2 đã xuất bản nếu không có lệnh dựng lại mới.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Chuyển động vector mượt khớp lời đọc trên nền video thật | Đường nối `S13` tự vẽ theo nhịp, kim đồng hồ `S33` quét đúng 18:00–06:00 trên nền clip `VA-24f`/`VA-17d`, 0 nền phẳng `#0F1216` | PRB-1, PRB-3 |
| CR-2 | Sẵn sàng mở rộng sang Tập 3+ | Tái sử dụng được template màu và thời gian từ `scenes.json` không phải vẽ lại thủ công | PRB-2 |

## 3. Acceptance criteria
- [ ] 1. Owner phê duyệt phương án kỹ thuật tại [PRO-007](../../../../Tasks/proposal/PRO-007.md) (ghi rõ `D-nnn` và cho phép cài gói ngoài) (PRB-1, PRB-2, A25).
- [ ] 2. Xuất hoàn chỉnh overlay động cho `S13` và `S33` (khớp `1920x1080 @ 30fps`) ghép lên footage thật qua `vidkit` (`video-scene --quality sample`), kiểm khung hình đầu/giữa/cuối và trình Owner xem trực tiếp (PRB-3, CR-1, CR-2, R-14).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Phương án A (`HTML5 + SVG + GSAP + Playwright` xuất overlay `RGBA` ghép qua `ffmpeg` / `vidkit`), giữ `vidkit` lõi cho audio/SRT/QA.
- **Decision / authority reference:** [PRO-007](../../../../Tasks/proposal/PRO-007.md) (`✅ Accepted`) và [D-155](../../../../Docs/Decisions/D-155_pro007-html5-svg-gsap-playwright-motion-overlay.md).
- **Rationale:** Đáp ứng nền trong suốt `RGBA` nổi trên phim lưu trữ `VA-24f`/`VA-17d`, kiểm soát chính xác timeline từng khung hình bằng `gsap` (MIT), không cần thêm dependency React nặng như Remotion.

### 4.2 Execution plan
| Step | Action | Target | Verification |
| :--- | :--- | :--- | :--- |
| 1 | Cài `Node.js` LTS (`26.13.1`), `playwright`, `gsap`, Chromium headless | `tools/motion-overlay/package.json` | `npm.cmd install` & `playwright install chromium` thoát 0 |
| 2 | Viết `render.mjs` xuất frame `RGBA` (`omitBackground: true`) + ghép `ffmpeg` | `tools/motion-overlay/render.mjs` | Chạy xuất 126 khung `1920x1080 @ 30fps` |
| 3 | Tạo template `S13` (*7 Streams → 5 Camps*) & `S33` (*18:00–06:00 Curfew Clock*) | `tools/motion-overlay/templates/` | Xuất `s13_pilot.mp4` (`12.71 s`) & `s33_pilot.mp4` (`13.10 s`) trên nền `VA-24f`/`VA-17d` |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu Owner chọn Phương án B (`Remotion`), cập nhật lại kế hoạch dựng bằng React/Remotion trước khi mở `Readiness: Ready`; nếu Owner chọn giữ thuần `vidkit`, chuyển task này sang `cancelled/` với lý do đã ghi.
- **Stop conditions:** Không tự cài `npm`/`playwright`/`remotion` hoặc thêm file cấu hình gói vào repo trước khi Owner duyệt `PRO-007`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Thư mục công cụ overlay (xác định sau khi `PRO-007` được duyệt) & 2 clip mẫu `S13`/`S33` | Template và mẫu dựng thí điểm trình Owner |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm tra trạng thái `✅ Accepted` trên [PRO-007](../../../../Tasks/proposal/PRO-007.md) và quyết định `D-155` | Owner đã phê duyệt bằng văn bản | [D-155](../../../../Docs/Decisions/D-155_pro007-html5-svg-gsap-playwright-motion-overlay.md) | ✅ Accepted (2026-11-24) |
| 2 | Xuất `s13_pilot.mp4` (`VA-24f`) và `s33_pilot.mp4` (`VA-17d`) và kiểm ảnh đầu/giữa/cuối | Chuyển động vẽ đường nối & kim đồng hồ mượt trên footage thật, 0 nền xanh/đen trơn, đúng safe zone | `tools/motion-overlay/out/s13_pilot_frames/`, `s33_pilot_frames/` | ✅ Passed (`12.71 s` & `13.10 s`, đã kiểm ảnh `composite_*.png`) |

- **Independent review:** Trình trực tiếp cho Owner duyệt chất lượng thí điểm trước khi áp dụng cho Tập 3.
