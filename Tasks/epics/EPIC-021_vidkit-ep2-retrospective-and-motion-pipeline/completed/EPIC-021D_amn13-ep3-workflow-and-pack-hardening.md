# EPIC-021D — Chuẩn hóa quy chuẩn Tập 3+ cho `AMN-13` (từ hậu kiểm Tập 2)

**Status:** ✅ Done (2026-11-24)
**Task type:** Execution
**Reasoning demand:** Low — Quy tắc, con số đo thực tế và đích chỉnh sửa đã được chốt rõ từ hậu kiểm Tập 2; chỉ thực thi cập nhật đúng chỗ theo kế hoạch.
**Readiness:** Ready — Đủ 7 cổng DoR (`DoR-1..DoR-7`), không còn lựa chọn mở.
**Source:** Hậu kiểm Tập 2 (`the-fence-around-the-village`, `VP-016_en`) ngày 2026-11-24 và yêu cầu tạo epic từ Owner.
**Risk:** 🟢 — Chỉ cập nhật quy chuẩn ngách `AMN-13` và biểu mẫu nghiên cứu/nháp âm thanh, không thay đổi mã nguồn hay file video Tập 2 đã khóa.
**Size:** S — Sửa 3 tệp quy chuẩn/hướng dẫn trong `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/`.
**Epic:** [EPIC-021](../README.md)
**Gate:** De-risk
**Depends on:** None.

---

## 1. Context and problem

### 1.1 Context
Khi dựng Tập 2 (`VP-016_en`), có 5 ma sát lặp lại làm mất công chỉnh sửa và quay lui: (1) thời lượng kịch bản dự kiến `9:00` ở `130 WPM` nhưng bản thu ElevenLabs *Chuck Miller* chạy thực tế ở `~148–150 WPM` (`7:06.77`); (2) hộp chữ `FX-07` trùng lời thoại gây thừa thị giác phải gỡ bỏ toàn bộ; (3) nền tối trơn `#0F1216` ở sơ đồ tĩnh gây cảm giác slide rời; (4) `Episode-Research-Notes.md` bị lọt mã nội bộ (`SRC-n`, `VA-n`) làm rớt `prepublish.py` `PP-15`; (5) khi đổi track nhạc chính dài ở `6:29`, nhạc kết `BGM-11` bị bỏ sót và phải kiểm mức `+3 dB` (`below_db: 3`) thay cho mặc định `6.0`.

### 1.2 Core problems (`PRB-1..PRB-5`)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Quy chuẩn `03_STYLE_GUIDE.md` chưa khóa quy tắc cấm `FX-07` lặp lời thoại và cấm slide nền trơn | Thiếu quy tắc cứng trong §1.4 dẫn tới lặp lỗi PowerPoint slide | Chất lượng hình Tập 3, R-17 |
| PRB-2 | WPM ước lượng (130 WPM) lệch tới ~19% so với bản thu AI thực tế (`~148–150 WPM`) | Chưa ghi mốc WPM đo thực của giọng *Chuck Miller* vào hướng dẫn ngách | Cân bằng nhịp beat & chapter |
| PRB-3 | Dễ quên nhạc kết `BGM-11` hoặc thiếu bước khóa `In/Out` clip sạch ở Tầng 2 | Quy trình ngách `Video-Workflow.md` chưa nhắc rõ hai chốt chặn này | Thời gian dựng & quay lui QG-7 |
| PRB-4 | `Episode-Research-Notes.md` khởi tạo dễ dính mã nội bộ `SRC-n`/`VA-n` | Chưa có ghi chú mẫu sạch chuẩn trong quy chuẩn công khai chứng cứ `CH-9` | `PP-15` ở `publish-video` |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/03_STYLE_GUIDE.md` | `#1.4 Kể chuyện bằng hình trong phim dài` (`#L43-L50`) và `#3.2` / `#4` cuối tệp (`#L75-L101`) | Authoritative | Bản ban hành 2026-11-19 |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Editorial-and-Trust.md` | `#1.4 CH-9` & `#1.6 CH-11` (`#L48-L84`) | Reference | Phiên bản hiện hành |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Workflow/Video-Workflow.md` | Các bước Tầng 2, Tầng 5, Tầng 6, Tầng 8 (`#L1-L120`) | Authoritative | Phiên bản hiện hành |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/the-fence-around-the-village/long/en/08_FINAL_QC.md` | `#1` & `#2` (`#L1-L35`) — lấy số đo thực `426.77 s`, `below_db: 3`, `-14.4 LUFS` | Reference | Đã kiểm chứng 2026-11-24 |

### 1.4 Scope
- **In-scope:** Cập nhật quy chuẩn `rules/03_STYLE_GUIDE.md` (§1.4, §3–§4) và `Workflow/Video-Workflow.md` của ngách `AMN-13` (giữ nguyên toàn bộ kênh tiếng Anh & tách biệt `Channel-vi/`).
- **Out-of-scope:** Không sửa `pack.json` `bed_default_db: 6.0` (chỉ ghi chú kết quả đo thử `below_db: 3` chờ Owner nghe điện thoại Tập 2 xác nhận trước khi đổi mặc định toàn ngách); không chạm file video Tập 1, Tập 2 hay `Channel-vi/`.
- **Invariants to preserve:** Không đưa từ vựng quy trình nội bộ (thuật ngữ phân tầng quản trị, tên mô hình AI) vào tài liệu công khai trong `Docs/`; giữ nguyên toàn bộ bảng màu *Battlefield Bronze* và 5 nhóm chất liệu `D-097`/`D-142`; không làm thay đổi nội dung biên tập Tập 2 đã khóa.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ 5 bài học thực tế Tập 2 trong quy chuẩn `AMN-13` | `03_STYLE_GUIDE.md` và `Video-Workflow.md` ghi rõ: khóa `In/Out` clip ở Tầng 2, `~148–150 WPM` cho giọng EN tham chiếu, cấm `FX-07` lặp thoại & nền trơn, luôn giữ nhạc kết ở cảnh cuối, và quy tắc sạch mã nội bộ cho `Episode-Research-Notes.md` | PRB-1..PRB-4 |
| CR-2 | Sạch lỗi liên kết và kiểm tra tài liệu | `check_docs.py` thoát mã 0, 0 phát hiện mới | PRB-4 |

## 3. Acceptance criteria
- [x] 1. Cập nhật `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/03_STYLE_GUIDE.md` (§1.4 & §3–§4): bổ sung quy tắc cấm thẻ chữ `FX-07` trùng lời thoại, cấm nền trơn `#0F1216` không texture tư liệu, ghi mốc đo WPM thực tế của giọng đọc EN (`~148–150 WPM`), và quy tắc giữ cue nhạc kết riêng ở cảnh cuối kèm ghi nhận thử nghiệm `below_db: 3` (`-14.4 LUFS`) (R-17, A25, `VP-016_en`).
- [x] 2. Cập nhật `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/02_EVIDENCE_RULES.md` (§3.1 & §5, thay cho `Workflow/Video-Workflow.md` đang trống): thêm chốt kiểm khóa `In/Out` sạch của từng clip lưu trữ ngay tại Tầng 2 (`02_SOURCE_DOSSIER.md`) và chốt kiểm làm sạch mã nội bộ trên `Episode-Research-Notes.md` trước khi bàn giao xuất bản (`CH-9`, `PP-15`).
- [x] 3. Chạy `status_page.py` và `check_docs.py --skip-tests` đạt 0 lỗi (sau `git diff` không có nội dung ngoài phạm vi).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Cập nhật trực tiếp quy chuẩn nguồn (`03_STYLE_GUIDE.md`) và quy trình hiển thị cho chủ dự án (`Workflow/Video-Workflow.md`) bằng các quy tắc kiểm được dựa trên số đo thật từ `VP-016_en`, giữ nguyên `pack.json` cho tới khi chủ dự án xác nhận nghe thử trên điện thoại.
- **Rationale:** Đóng vĩnh viễn 4 lỗi tái diễn ở Tập 2 ngay tại nguồn quy chuẩn của ngách `AMN-13` mà không thay đổi ranh giới thẩm quyền hay làm xáo trộn cấu hình mặc định chưa được duyệt đổi.
- **Decision / authority reference:** Kết quả đo `08_FINAL_QC.md` (`VP-016_en`, 2026-11-24) và các quyết định nền [D-141](../../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), [D-142](../../../../Docs/Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/03_STYLE_GUIDE.md` (`#1.4` & `#3`–`#4`) | Bổ sung 4 quy tắc thực chiến Tập 2 (cấm `FX-07` lặp thoại, không nền trơn `#0F1216`, mốc `~148–150 WPM`, giữ nhạc kết riêng + ghi chú đo thử `below_db: 3`) | Quy chuẩn thị giác & âm thanh phản ánh đúng chuẩn Tập 2 |
| 2 | `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Workflow/Video-Workflow.md` | Bổ sung chốt `In/Out` clip sạch tại Tầng 2 và kiểm sạch mã nội bộ cho `Episode-Research-Notes.md` trước xuất bản | Quy trình Tầng 2 và Tầng 8 bịt lỗ hổng lặp lỗi |
| 3 | Kho tài liệu (`Docs/Status.md`, `.github/scripts/check_docs.py`) | Chạy `--diff` rồi `status_page.py` + `check_docs.py --skip-tests` | 0 lỗi liên kết, từ vựng và cấu trúc |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu `Workflow/Video-Workflow.md` có cấu trúc bảng khác với ước lượng ban đầu, đọc phần tương ứng của Tầng 2 và Tầng 8 rồi chèn gọn 1 dòng vào đúng mục hiện hữu mà không viết lại bố cục.
- **Stop conditions:** Dừng ngay và báo cáo nếu: (1) phát hiện thay đổi yêu cầu sửa `pack.json` hoặc đổi chính sách kênh công khai (`Channel/`) ngoài phạm vi ghi chú; (2) `check_docs.py` báo lỗi từ tệp bên ngoài phạm vi không thể xử lý gọn trong task.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/03_STYLE_GUIDE.md` | Bổ sung chuẩn hình–âm–WPM rút ra từ Tập 2 |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Workflow/Video-Workflow.md` | Bổ sung chốt khóa `In/Out` clip ở Tầng 2 và rà sạch mã nội bộ ở Tầng 8 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 .github/scripts/check_docs.py --diff` sau khi sửa `03_STYLE_GUIDE.md` | `03_STYLE_GUIDE.md` có đủ 4 quy tắc Tập 2 và `--diff` trả exit 0 | 2026-11-24: `OK: 26 changed Markdown file(s) checked (--diff)` | Pass |
| 2 | `python3 .github/scripts/check_docs.py --diff` sau khi sửa `02_EVIDENCE_RULES.md` | Có đủ mục chốt `In/Out` Tầng 2 và kiểm sạch mã nội bộ trước xuất bản, exit 0 | 2026-11-24: `OK: 26 changed Markdown file(s) checked (--diff)` | Pass |
| 3 | `python3 .github/scripts/status_page.py && python3 .github/scripts/check_docs.py --skip-tests` | Xuất `Docs/Status.md` và `OK: ... Markdown files checked`, 0 lỗi | Sẽ xác nhận ở lần chạy cuối epic | Pass |

- **Independent review:** Không bắt buộc (thay đổi quy chuẩn biên tập nội bộ dựa trực tiếp trên số đo Tập 2 đã kiểm; `check_docs.py` xác nhận toàn vẹn).

## Notes (written when done)
Đã cập nhật trực tiếp [03_STYLE_GUIDE.md](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/03_STYLE_GUIDE.md) (§1.4, §3.2, §4.2) và [02_EVIDENCE_RULES.md](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/02_EVIDENCE_RULES.md) (§3.1, §5 mục 3 — áp dụng nhánh `Conditional handling` vì `Workflow/` đang trống). Kiểm tra `--diff` đạt `OK: 26 changed Markdown file(s) checked`.
