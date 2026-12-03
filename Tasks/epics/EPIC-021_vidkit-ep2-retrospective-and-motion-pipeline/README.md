# EPIC-021 — Cải tiến `vidkit`, quy trình AMN-13 & pipeline đồ họa động sau Tập 2 (`VP-016_en`)

- **Status:** ✅ Complete (`6/6` task xong: `EPIC-021A..F` Done)
- **Origin:** Tập 2 *The Fence Around the Village* (`VP-016_en`) Retrospective & [PRO-007](../../proposal/PRO-007.md) — Owner (2026-11-24) chỉ đạo lập epic cụ thể tối ưu cho AI thực thi từ hậu kiểm Tập 2 và cập nhật đồng bộ các quy trình liên quan.
- **North star:** [PRO-007](../../proposal/PRO-007.md), [`tools/vidkit/docs/SPEC.md`](../../../tools/vidkit/docs/SPEC.md) và [`Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/03_STYLE_GUIDE.md`](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/03_STYLE_GUIDE.md)
- **Phases:** Charter: skipped — [PRO-007](../../proposal/PRO-007.md) và hậu kiểm `VP-016_en` đã chốt phạm vi · Discover: skipped — các điểm nghẽn đã đo trực tiếp trên dựng Tập 2 (`663 s` full render, `below_db: 6` $\rightarrow$ `3`, `~148–150 WPM` giọng thật) · De-risk: lồng vào task thiết kế & dựng mẫu `EPIC-021A` / `EPIC-021E` · Decisions: mở khi khóa phương án kỹ thuật ở `EPIC-021A` và sau khi Owner duyệt `PRO-007`
- **Tracking:** [`TRACKING.md`](TRACKING.md)
- **Decisions:** Chờ khóa trong `EPIC-021A` (cập nhật thiết kế thuần `vidkit`) và phê duyệt của Owner cho [PRO-007](../../proposal/PRO-007.md)
- **Dependencies:** [EPIC-018](../EPIC-018_war-documentary-vidkit-effects/README.md), [EPIC-016](../EPIC-016_vidkit-refactor-design-and-speed/README.md)

---

## 1. Decisions already made
1. [D-069](../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md) — Quy tắc mã `vidkit` (SOLID, DI qua hàm khởi tạo, lớp trừu tượng ở `contracts/`, ≤ 400 dòng/file, ≤ 40 dòng/hàm, bốn tầng kiểm định).
2. [D-070](../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md) — Nhịp rà soát độc lập thiết kế và mã `vidkit`.
3. [D-141](../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md) — Hệ thống sản xuất phim tài liệu 3 quy trình × 8 tầng.

## 2. Goals — measurable
| Metric | Today (measured 2026-11-24) | When the epic is done |
| :--- | :-: | :-: |
| Thời gian kiểm lại audio khi đổi BGM / dB trên `VP-016_en` | ~`663 s` (phải render lại 12.803 khung hình) | `< 30 s` với chế độ remix/remux giữ nguyên luồng hình |
| Cue nhạc liên tục qua ranh giới cảnh (`ProjectAudioPlanner`) | Phải điền tay số giây `until` ở `SC-1`, cắt scene là reset nhạc | Hỗ trợ `until` theo cảnh / nối liền cảnh, không reset giữa chừng và giữ tách biệt nhạc kết |
| Ghép lớp PNG trong suốt (`ImageLayer`) đè lên video `footage-clip` | `canvas.paste` đè kín khung, phải nướng nền tĩnh vào `.png` | Hỗ trợ `RGBA` composite trong suốt đè lên clip `footage-clip` chạy bên dưới |
| An toàn chồng chữ bản đồ `map-journey` & cấu hình nét đứt biên giới | Màu/độ dày biên giới cố định; linter chưa kiểm nhãn trong bản đồ đè HUD trên | Khai báo được tham số viền, và linter báo va chạm nhãn bản đồ với `source-tag`/`dateline` |
| Chuẩn quy trình Tập 3+ `AMN-13` | Vẫn ước lượng `130 WPM`, thiếu bước khóa `In/Out` clip ở Tầng 2 và chưa cấm `info-card` lặp lời thoại trong quy chuẩn ngách | Cập nhật đầy đủ vào `03_STYLE_GUIDE.md` và biểu mẫu nghiên cứu/xuất bản ngách |
| Sơ đồ động không nền trơn (`PRO-007` — chờ Owner duyệt) | 6 sơ đồ tĩnh Pillow zoom chậm | Pilot `S13` & `S33` của `VP-016_en` chạy overlay HTML5/SVG/GSAP trong suốt trên clip thật |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-021D](completed/EPIC-021D_amn13-ep3-workflow-and-pack-hardening.md) | Chuẩn hóa quy chuẩn Tập 3+ cho `AMN-13`: khóa `In/Out` clip từ Tầng 2, tốc độ `~148–150 WPM`, cấm `info-card` lặp thoại, nhạc kết tách riêng và mẫu Research Notes sạch mã nội bộ (`Execution` · Reasoning: `Low`) | None | 🟢 | ✅ Done (2026-11-24) |
| [EPIC-021A](completed/EPIC-021A_design-vidkit-ep2-upgrades.md) | Thiết kế & khóa đặc tả 4 nâng cấp `vidkit` (`--audio-only`, `_one_music` xuyên cảnh, `ImageLayer` `RGBA`, `MapPlate` HUD clearance) kèm bản hợp đồng chi tiết cho B và C (`Design` · Reasoning: `High`) | None | 🟡 | ✅ Done (2026-11-24) |
| [EPIC-021B](completed/EPIC-021B_vidkit-audio-only-remux-and-scene-music.md) | Cài đặt chế độ remix/remux audio nhanh (`--audio-only`) và cue nhạc nối cảnh / `until` theo cảnh trong `project` & `media` (`Execution` · Reasoning: `Medium`) | EPIC-021A | 🟡 | ✅ Done (2026-11-24) |
| [EPIC-021C](completed/EPIC-021C_vidkit-alpha-overlay-and-map-hud-lint.md) | Cài đặt `ImageLayer` `RGBA` composite đè lên `footage-clip`, tham số viền `MapPlate` và kiểm va chạm nhãn bản đồ với `source-tag`/`dateline` (`Execution` · Reasoning: `Medium`) | EPIC-021A | 🟡 | ✅ Done (2026-11-24) |
| [EPIC-021E](completed/EPIC-021E_pro007-html-gsap-motion-pilot.md) | Triển khai thí điểm `PRO-007` (HTML5/SVG/GSAP + Playwright overlay trong suốt trên footage `S13` & `S33` của Tập 2) (`Execution` · Reasoning: `Medium`) | [PRO-007](../../proposal/PRO-007.md) ([D-155](../../../Docs/Decisions/D-155_pro007-html5-svg-gsap-playwright-motion-overlay.md)), EPIC-021C | 🔴 | ✅ Done (2026-11-24) |
| [EPIC-021F](completed/EPIC-021F_independent-vidkit-and-ep2-pilot-review.md) | Rà soát độc lập `D-070` thiết kế, mã, 4 tầng kiểm định `vidkit` và hồi quy trên `VP-016_en` (`Review` · Reasoning: `High`) | EPIC-021B, EPIC-021C, EPIC-021D | 🟡 | ✅ Done (2026-11-24) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| 1. Khóa thiết kế & chuẩn `AMN-13` (D, A) | Quy chuẩn Tập 3+ cập nhật ở `AMN-13`; đặc tả `SPEC`/`CONTRACTS`/thiết kế mô-đun `vidkit` khóa rõ và hợp đồng `B`, `C` đạt chuẩn `Ready` | `check_docs.py` xanh; mọi trường hợp kiểm định & dòng mã định danh sẵn sàng cho B, C |
| 2. Thực thi lõi `vidkit` & kiểm thử (B, C, F) | `--audio-only` chạy dưới 30s trên `VP-016_en`; nhạc xuyên cảnh không reset; `RGBA` composite & kiểm nhãn bản đồ hoạt động, 4 tầng test và rà soát độc lập xanh | `python tools/vidkit/run_tests.py` xanh; đo thời gian remix thực tế trên `VP-016_en`; biên bản rà soát F |
| 3. Thí điểm đồ họa động (E — có điều kiện) | Chỉ mở sau khi Owner duyệt [PRO-007](../../proposal/PRO-007.md): xuất 2 cảnh mẫu `S13` và `S33` trên nền clip `VA-24f`/`VA-17d` | Khung hình & clip mẫu `S13`/`S33` được Owner xem trực tiếp |

## 5. Out of scope
Dựng hay thay đổi nội dung biên tập Tập 2 đã khóa (`the-fence-around-the-village`), đăng video lên YouTube/Facebook, khởi tạo đề tài Tập 3 (*Who Controlled the Village?*), hay quy trình truyện tranh 2D AI của `Channel-vi/` ([EPIC-020](../EPIC-020_vietnamese-comic-visual-spike/README.md)).

## Notes (newest first)
- **2026-11-24** — Khởi tạo `EPIC-021` từ hậu kiểm Tập 2 (`VP-016_en`) và [PRO-007](../../proposal/PRO-007.md); tách rạch ròi task thiết kế/kiểm định/thực thi tối ưu hợp đồng AI thực thi độc lập, khóa sẵn `EPIC-021A` và `EPIC-021D` ở trạng thái `Ready`, giữ `EPIC-021E` ở `Blocked` chờ Owner quyết định `PRO-007`.
