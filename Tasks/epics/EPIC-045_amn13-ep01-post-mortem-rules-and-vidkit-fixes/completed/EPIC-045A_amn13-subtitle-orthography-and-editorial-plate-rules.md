# EPIC-045A — Chuẩn hóa Rule `AMN-13`: Tách Chính tả `.srt` với TTS & Khóa Bố cục Plate Biên tập

**Status:** ✅ Done
**Task type:** Execution
**Reasoning demand:** Medium — Cần viết rule rõ ràng, ngắn gọn, không trùng lặp và đồng bộ cả `AMN-13/rules/03_STYLE_GUIDE.md` lẫn quy trình kiểm Tầng 8 (`WORKFLOW_08`)
**Readiness:** Ready — Toàn bộ nguyên nhân gốc và ngưỡng thông số đã đo kiểm xong trên `VP-039_en` (`44/44` sheets)
**Source:** Owner trong chat (`2026-12-13`): *"và sau khi vidfeo làm xong, có cần update rule gì ko nhỉ?"* $\rightarrow$ *"oki lập epic, viẻt task đi, tui sẽ làm sao"*
**Risk:** 🟢 — Sửa tài liệu quy chuẩn và checklist, không ảnh hưởng video đã render
**Size:** S — Sửa `2` file quy chuẩn markdown, không chạm code sản xuất
**Epic:** [EPIC-045 README](../README.md)
**Gate:** Implement / Standardize
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Trong quá trình dựng và soi 44 tờ contact sheet của `EP-01` (`VP-039_en`), 2 nhóm lỗi lặp lại chỉ được phát hiện ở phút chót (Tầng 8) vì quy chuẩn hiện tại chưa nêu tường minh:
1. Tầng 5 (`05b_VOICE_PRODUCTION.md`) dùng chính tả đọc âm cho `Eleven v4` (`"A-K-forty-seven"`, `"P-P-Sh-forty-one"`, `"M-fourteen"`, `"nineteen sixty-two"`), nhưng `vidkit` lấy thẳng `"text"` của voice track xuất `.srt`.
2. Trên các plate biên tập giấy (`FX-01`), `dz < 0` làm hở viền xám 4 cạnh (`S49`), `dz > 0` cắt chữ tiêu đề sát mép trái (`S28`, `S51`), `"source": "none"` in literal chữ `"none"` lên màn hình, và `source_y` mặc định (`0.04`) đè lên tiêu đề đầu khung hoặc nhãn góc phải `Illustrative AI texture`.

### 1.2 Core problems (`PRB-1..2`)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Phụ đề `.srt` xuất ra giữ dạng đánh vần TTS thay vì chính tả tiếng Anh chuẩn | `03_STYLE_GUIDE.md` & `WORKFLOW_08` chưa quy định bước ánh xạ TTS spoken text $\rightarrow$ display orthography trong `timeline.json` trước `video-make` | `EP-02+`, `DL-4`, `DL-5` |
| PRB-2 | Plate đồ họa biên tập bị hở viền, mất chữ sát mép hoặc đè dòng `source` lên tiêu đề/nhãn AI | Thiếu quy chuẩn thông số `dz`, `source_y`, `source_column` và lệnh cấm `"source": "none"` khi dùng `FX-01` | `EP-02+`, `CH-9` |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [`Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/03_STYLE_GUIDE.md`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/03_STYLE_GUIDE.md) | §1.2, §1.4 | Authoritative | Baseline commit `b4177f76` |
| [`Docs/Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md`](../../../../Docs/Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md) | Bước dựng & kiểm phụ đề `.srt` | Authoritative | Baseline commit `b4177f76` |
| [`Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/HANDOVER.md`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/HANDOVER.md) | §1 | Reference | `2026-12-13` |

### 1.4 Scope
- **In-scope:** Cập nhật `03_STYLE_GUIDE.md` (§1.2 & §1.4) và `WORKFLOW_08_PRODUCTION_VALIDATION.md` (thêm mục kiểm chính tả `.srt` vs đọc âm TTS trước `video-make`).
- **Out-of-scope:** Không sửa `05b_VOICE_PRODUCTION.md` của `EP-01` hoặc file `VP-039_en`; không thêm quy tắc mã `vidkit` (`EPIC-045C`).
- **Invariants to preserve:** Giữ nguyên hệ thống 8 tầng (`D-141`), chuẩn switchable `.srt` bản dài (`D-185`), và không sao chép trùng spec giữa tầng chung (`WORKFLOW_08`) và ngách (`03_STYLE_GUIDE.md`).

---

## 2. Evaluation criteria (`CR-1..2`)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Có quy tắc tách văn bản TTS vs `.srt` trước `video-make` | `100%` kiểm tra trước build nêu rõ chuyển đánh vần (`nineteen sixty-two` $\rightarrow$ `1962`, `A-K-forty-seven` $\rightarrow$ `AK-47`) vào `"text"` của `timeline.json` | PRB-1 |
| CR-2 | Khóa tham số an toàn cho plate `FX-01` trong `03_STYLE_GUIDE.md` | Nêu rõ 4 ràng buộc: `dz >= 0` (cấm `< 0` từ `1.0`), `dz = 0` với nền chữ sát mép (hoặc margin `>= 80 px` + `1` lớp động đạt `LINT-STILL`), `source_y: 0.955` `source_column: "left"` tách khỏi tiêu đề & `Illustrative AI texture`, và cấm truyền chuỗi `"source": "none"` | PRB-2 |

---

## 3. Acceptance criteria
- [x] 1. `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/03_STYLE_GUIDE.md` §1.2 bổ sung quy tắc tách chính tả hiển thị `.srt` khỏi văn bản đọc âm TTS (`CR-1`, `PRB-1`).
- [x] 2. `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/03_STYLE_GUIDE.md` §1.4 bổ sung bộ ràng buộc plate `FX-01` (`dz`, lề tiêu đề, `source_y: 0.955` trái, cấm literal `"source": "none"`) (`CR-2`, `PRB-2`).
- [x] 3. `Docs/Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md` bổ sung check đối chiếu chính tả hiển thị của `"text"` trong `timeline.json` trước khi chạy `vidkit video-make` (`CR-1`).
- [x] 4. Chạy `status_page.py` và `check_docs.py` đạt `exit 0`.

---

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Ghi trực tiếp nguyên tắc chung về chuẩn hóa `"text"` phụ đề trước `video-make` vào `WORKFLOW_08`, và ghi quy chuẩn bố cục plate *Historical Editorial* / *Field Guide* đặc thù của ngách vào `AMN-13/rules/03_STYLE_GUIDE.md`.
- **Rationale:** Giữ đúng ranh giới One Source of Truth: luật dùng chung nằm ở `WORKFLOW_08`, thông số mỹ thuật & `source-tag` riêng của `AMN-13` nằm ở `03_STYLE_GUIDE.md`.
- **Decision / authority reference:** `D-141`, `D-185`, kinh nghiệm đã xác nhận ở `EP-01` (`VP-039_en`).

### 4.2 Execution plan
| Step | Target file | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `AMN-13/rules/03_STYLE_GUIDE.md` §1.2 | Thêm tiểu mục chuẩn hóa chính tả `.srt` tách khỏi văn bản đọc âm `05b` | Có quy tắc check chữ `.srt` trước build |
| 2 | `AMN-13/rules/03_STYLE_GUIDE.md` §1.4 | Thêm tiểu mục ràng buộc plate `FX-01` (`dz`, `source_y: 0.955`, cấm `"source": "none"`) | Có thông số rõ cho `write-storyboard` & `validate-production` |
| 3 | `WORKFLOW_08_PRODUCTION_VALIDATION.md` | Bổ sung check chính tả `.srt` vào danh sách kiểm định trước render full | Mọi ngách đều chặn lỗi đánh vần TTS lọt vào `.srt` |
| 4 | Repo checks | Chạy `python3 .github/scripts/status_page.py` và `check_docs.py` | Exit `0`, `0` findings |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — giữ nguyên các quy tắc hiện có trong `03_STYLE_GUIDE.md` và `WORKFLOW_08`.
- **Stop conditions:** Dừng ngay nếu thay đổi làm mâu thuẫn với `D-185` (nguyên tắc không burn-in phụ đề thoại trên bản dài) hoặc `check_docs.py` báo lỗi liên kết.

---

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/rules/03_STYLE_GUIDE.md` | Bổ sung quy tắc `.srt` & bố cục plate `FX-01` |
| `Docs/Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md` | Thêm check đối chiếu chính tả `.srt` trước `video-make` |

---

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm tra trực tiếp §1.2 trong `03_STYLE_GUIDE.md` | Có đoạn quy định tách TTS spoken vs `.srt` display orthography | `03_STYLE_GUIDE.md` §1.2, bullet "Chính tả hiển thị tách khỏi chữ đọc âm TTS" | Pass |
| 2 | Kiểm tra trực tiếp §1.4 trong `03_STYLE_GUIDE.md` | Có đủ 4 ràng buộc `dz`, margin, `source_y`, cấm `"source": "none"` | `03_STYLE_GUIDE.md` §1.4, mục "Plate biên tập `FX-01`" | Pass |
| 3 | Kiểm tra trực tiếp `WORKFLOW_08_PRODUCTION_VALIDATION.md` | Có dòng kiểm chính tả `.srt` trước bước render full | `WORKFLOW_08` Step 2 | Pass |
| 4 | `python3 .github/scripts/status_page.py; python3 .github/scripts/check_docs.py` | In `OK:` và thoát mã `0` | `check_docs.py`: `OK: 1790 Markdown files checked` | Pass |

- **Independent review:** Có (agent mới, cùng mô hình: độc lập về ngữ cảnh), kết quả ở Notes.

## Notes (written when done)
- Quy tắc chung (tách chữ đọc âm khỏi chữ hiển thị) ở `WORKFLOW_08`; thông số plate và ví dụ `AMN-13` ở `03_STYLE_GUIDE.md`, chỉ liên kết sang nhau, không chép trùng.
- Review độc lập (agent mới, cùng mô hình): 1 lỗi chặn (quy tắc `source_y: 0.955` mâu thuẫn với nhãn `source-tag` ở `y = 56` và vùng an toàn Short) đã sửa bằng cách ghi rõ phạm vi (chỉ plate `FX-01` phim dài, ngoại lệ của `CH-9`); đã bỏ đoạn chép lại quy trình ở style guide; thêm `inputs.subtitles` cho ngách không dùng `timeline.json`. Lưu ý: task ghi mặc định `source_y` là `0.04`, thực tế mặc định lấy từ `pack.json` của ngách (`56` trên khung `1080`); số `0.04` không dùng trong quy tắc.
- Các con số (`dz, lề `80 px`, `source_y: 0.955`) lấy từ hậu kiểm `VP-039_en` ghi trong task, chưa chạy lại ở `EP-02`. `timeline.json` của `VP-039_en` đang dùng đúng `dz: 0.0` và `source_y: 0.955` cho các plate.
