# EPIC-057D — Biên bản rà soát độc lập (`D-251` `OPT-B`)

- **Ngày review:** 2026-12-30
- **Phạm vi:** Toàn bộ `git diff tools/vidkit/` sau `EPIC-057C1`, `C2`, `C3` đối chiếu [D-251](../../Decisions/D-251_vidkit-editor-intuition-redesign.md).
- **Giới hạn độc lập:** Độc lập về **ngữ cảnh** (phiên đọc chỉ-đọc mới `75f05a8c-8982-4094-ac88-69e8c59ba715`), cùng họ model.
- **Kết luận (`Verdict`):** **`Refactor`** — **CHƯA ĐỦ ĐIỀU KIỆN ĐÓNG `EPIC-057`** (`2` Blocking, `5` Needs fixing, `3` Minor).

---

## 1. Các lỗi phát hiện

### Blocking
1. **B1 — `clamp_warnings` là mã chết trong production (`RF-05` chưa đạt):**
   - `CinematicFullbleed` ghi `self._clamp_warnings`, nhưng chưa có consumer production nào (`video_build_cli.py`, `cinematic_factory.py`, linter) đọc/in ra.
   - `_clamp_focal` (`cinematic_fullbleed.py:167-168`) vẫn kẹp `focal`/`focal_from`/`focal_to` vào `[0.0, 1.0]` không ghi cảnh báo.
2. **B2 — Doctest hỏng trong `cinematic_depth.py` (`RF-08`):**
   - `plate_shift_px(("p", 16, 1.0, "normal"), 0.5)` trả `8.0` (theo `OPT-B` neo gốc `0`), doctest cũ còn ghi `0.0`. *(Đã sửa cùng ngày 2026-12-30.)*

### Needs fixing
3. **N1 — `_link_continuous_shots` dùng `repr()` và bỏ qua gap/join (`RF-01`, `RF-02`, `RF-10`):** `scene_edit_compiler.py:91-110` so khóa bằng `repr(...)`, không kiểm kề nhau về thời gian (`start - prev_end <= EPS`), không kiểm hard cut (`joins[idx] is None`), và bỏ qua lớp `comic-motion`.
4. **N2 — `RF-23` (`MasterFrameMotionLayer`) mới làm một nửa:** thiếu `total_seconds`, chưa tự nối từ compiler, test chỉ so `_span_offset` chứ chưa kiểm pixel pha `draw()`.
5. **N3 — Bẫy tuple 7 vs 9 phần tử trong `cinematic_depth.py` (`RF-09`):** `as_plate_spec()` vẫn âm thầm cắt 9-tuple thành 7-tuple nếu có caller gọi nhầm.
6. **N4 — Trùng lặp trong `cinematic_continuity.py`:** `_boundary_issues()` và `check_cinematic_continuity()` lặp vòng duyệt cặp; `_depth_problems()` và `_depth_scale_problems()` lặp cấu trúc 3 nhánh hero/flat.
7. **N5 — `cinematic_fullbleed.py` vượt giới hạn kích thước:** `448` dòng (`> 400`), `__init__` = `44` dòng và `draw` = `41` dòng (`> 40`).

### Minor
8. **M1 — Comment cũ mâu thuẫn `D-251`:** `cinematic_depth.py:126` còn ghi `-0.5..+0.5 * parallax_px`. *(Đã sửa cùng ngày 2026-12-30.)*
9. **M2 — Dựng `Finding("LINT-CAM-CONT", ...)` inline trong `video_build_cli.py:258-260`** (`396/400` dòng).
10. **M3 — Assertion yếu ở `64×64` trong `test_cinematic_depth.py:101`** (sub-pixel `0.35 px` làm tròn về `0`; assertion `720p` ngay dưới mới chứng minh thật `+16 px`).

---

## 2. Đối chiếu từng `RF-nn` của `D-251`

| Hạng mục | Trạng thái | Ghi chú |
| :--- | :-: | :--- |
| `RF-04`, `RF-12`, `RF-17`, `RF-19`, `RF-20`, `RF-21`, `RF-22` | **Pass** | Đã cài đặt đúng, pass test |
| `RF-01`, `RF-02`, `RF-08`, `RF-09`, `RF-10`, `RF-23` | **Partial** | Xem `N1`, `N2`, `N3` (và `B2`/`M1` đã sửa) |
| `RF-05` | **Fail** | Xem `B1` (`clamp_warnings` chưa nối ra CLI/build; `_clamp_focal` còn im lặng) |

## 3. Chưa xác minh
- Chưa render contact sheet **`>= 3 fps` trên tài sản thật** (phiên chỉ đọc).
- Chưa kiểm tra tương thích của `AMN-16` timeline dưới mặc định mới `OPT-B`.

---

## 4. Re-review vòng 2 (sau redesign sạch theo `EPIC-057E`, 2026-12-30)

- **Phiên review:** `34b61a41-c071-4a8a-89da-3213197e4c54` (độc lập ngữ cảnh, cùng họ model).
- **Kết luận:** **`PASS WITH MINOR`** (`0` Blocking, `0` Needs fixing, `4` Minor).
- **Đã xác nhận đóng sạch:** `B1` (`LINT-CLAMP` nối vào `continuity_lint_findings()` và `video_build_cli.py`, `_clamp_focal` có ghi cảnh báo), `B2` & `M1` (`doctest` `7/7` pass), `N1` (canonical JSON + adjacency + `joins[run_end] is None` + `comic-motion`), `N2` (`total_seconds` + test pixel `draw()`), `N3` (`DepthPlate` xóa bẫy 7/9-tuple), `N4` (`check_cinematic_continuity()` gọi thẳng `continuity_report()`), `N5` (mọi file `<= 394` dòng, mọi hàm `<= 38` dòng).
- **4 ghi chú Minor (không chặn đóng epic):** (1) `_clamp_focal` lặp cảnh báo khi `focal_from/to` rỗng; (2) `_canonical_key` chưa đưa `focal`/`grade`/`grain`/`foreground`; (3) `"transition": "cut"` tường minh ngắt run còn bỏ trống thì nối; (4) `master_frame_motion.py` lưu `_total_seconds` chưa dùng trong `draw()`.
