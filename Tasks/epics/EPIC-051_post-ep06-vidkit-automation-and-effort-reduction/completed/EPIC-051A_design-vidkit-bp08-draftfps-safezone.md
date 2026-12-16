# EPIC-051A — Thiết kế đặc tả cho `vidkit` lint `BP-08`, cờ `--draft-fps 1` và lưới `safezone`

**Status:** ✅ Done (2026-12-16)
**Task type:** Design
**Reasoning demand:** High — requires aligning new lint heuristics and 1-fps draft rendering with existing `vidkit` contracts, render adapters, and frame layout checks without breaking legacy scenes
**Readiness:** Ready
**Source:** Owner post-EP-06 directive, 2026-12-16 (*"còn lại thì pull, sau đó lập epic cho tui, sau đó push và merge"*)
**Risk:** 🟡 — poorly calibrated lint thresholds could trigger false flags on intentional editorial holds
**Size:** M — one design spec in `tools/vidkit/docs/` plus unlocking `EPIC-051B` and `EPIC-051C` contracts
**Epic:** [EPIC-051](../README.md)
**Gate:** De-risk
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Trong quá trình dựng `EP-06` (`VP-041_en` Short và `VP-042_en` Long), nhiều lỗi thị giác và âm thanh được ghi vào tài liệu `BP-08` ([Best-Practice-Visuals](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Best-Practice-Visuals/README.md) §1 `BP-08`) nhưng chưa được kiểm tự động trong `tools/vidkit/`. Ngoài ra, mức `--quality preview` (`480p @ 10 fps`) chưa đủ sắc nét để soi trôi chữ `0 px` hoặc mép phụ đề ở `1080p`.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Ảnh gốc `VA-nn` bị lặp quá 7 giây trên Short (`S07–S09` `17 s`) hoặc bị double-crop làm mất toàn cảnh (`MO-13`) không bị `vidkit` bắt | Lint chỉ kiểm ở tên file trung gian (`PL-*`) mà không truy ngược về nguồn gốc `VA-nn` trong `asset-register.md` / `manifest` và tổng biên phóng đại tích lũy | O2, AC3, C3 |
| PRB-2 | Chữ và huy hiệu bị đưa chung vào ảnh chạy `zoompan` khiến chữ trôi theo camera, hoặc `zoom-in` quá `45%`, hoặc `BGM` chìm `> 15 dB` | Không có luật kiểm liên kết giữa lớp `media` chuyển động và lớp chữ, phân bố chuyển động toàn timeline và khoảng âm lượng `v-m` theo ngách | O2, AC3 |
| PRB-3 | Không có bước dựng nhanh `1080p @ 1 fps` để rà khung và chữ trước khi chờ `video-make` `30 fps`, cũng không có lưới vùng an toàn bật nhanh | `render_adapters` chỉ khóa `--quality preview` ở `480p @ 10 fps` | O3, C3 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [D-234](../../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md) | §2 (`EPIC-051` scope) | Authoritative | `2026-12-16` |
| [Best-Practice-Visuals](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Best-Practice-Visuals/README.md) | §1 (`BP-06`, `BP-07`, `BP-08`) | Authoritative | `2026-12-16` |
| `tools/vidkit/docs/SPEC.md` | Full CLI & lint architecture | Reference | HEAD |
| `tools/vidkit/docs/CONTRACTS.md` | Scene, timeline & render contracts | Authoritative | HEAD |
| `.agents/rules/vidkit-code-rules.md` | Code boundaries and test rules | Authoritative | HEAD |

### 1.4 Scope
- **In-scope:** Khảo sát mã hiện có của `tools/vidkit` cho lint bố cục, `video-sound`, `render_adapters` và xuất một bản thiết kế chi tiết (`OPT-A/OPT-B`) kèm ngưỡng chính xác, sơ đồ kiểm thử và nâng cấp `EPIC-051B`/`EPIC-051C` lên `Ready`.
- **Out-of-scope:** Sửa trực tiếp mã nguồn Python trong `tools/vidkit/` (thuộc `EPIC-051B` và `EPIC-051C`).
- **Invariants to preserve:** Tương thích ngược toàn bộ bài kiểm thử hiện có trong `tools/vidkit/run_tests.py`; mọi quy tắc viết mã phải tuân thủ `.agents/rules/vidkit-code-rules.md` (`no silent fallbacks`, không trùng lặp logic, ngưỡng mới không phá các tập cũ trừ khi bật tường minh qua config ngách hoặc cảnh báo `REVIEW`).

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Độ phủ kiểm định `BP-08` không báo động giả | Phát hiện được `VA-nn` giữ `> 7 s` (Short), double-crop `MO-13`, chữ chung ảnh chuyển động, `zoom-in > 45%` và `BGM > 15 dB` dưới giọng; `0` lỗi giả trên `EP-06` v1.4 | PRB-1, PRB-2 |
| CR-2 | Tốc độ và độ nét chế độ kiểm khung `1 fps` | Thiết kế `--draft-fps 1` giữ độ phân giải `1080p` (`1920×1080` hoặc `1080×1920`), giảm số khung dựng `30x` so với `30 fps`, cùng tùy chọn vẽ khung `safezone` gỡ lỗi | PRB-3 |

## 3. Acceptance criteria
- [x] 1. Hoàn tất tài liệu thiết kế kiến trúc trong `tools/vidkit/docs/` (hoặc quyết định `D-nnn` nếu cần đổi hợp đồng CLI) phân tích rõ điểm nối code cho `BP-08` lint, `--draft-fps 1` và `safezone` overlay (`O2, O3, AC3, C3`).
- [x] 2. Cập nhật và mở khóa `EPIC-051B` và `EPIC-051C` đủ các mục `DoR-1..DoR-7` ở trạng thái `Ready` với danh sách test cụ thể (`AC3, AC5`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** So sánh tối thiểu `SL-01` (mở rộng `video-build --lint-only` + flag CLI `--draft-fps 1` / `--safe-zone-grid`) với `SL-02` (tách lệnh kiểm tra độc lập) trên `tools/vidkit/vidkit/`, đối chiếu `CR-1` và `CR-2` rồi chốt phương án để hoàn thiện hợp đồng cho `EPIC-051B/C`.
- **Rationale:** Cần đo chính xác đường dẫn đọc `VA-nn` alias và nơi `preview_fps` được truyền trong `render_adapters` trước khi viết code theo [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md).
- **Decision / authority reference:** [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md), [D-234](../../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/vidkit/` (lint, inspect, render modules) | Đọc và lập bản đồ các điểm nối hàm kiểm bố cục, âm thanh và tốc độ khung | Có bảng ánh xạ chính xác từng symbol & dòng cho `EPIC-051B/C` |
| 2 | `tools/vidkit/docs/` (`DESIGN_BP08_DRAFT1FPS.md`) | Soạn thiết kế đặc tả đầy đủ `OPT-A/B`, ngưỡng lint, cờ CLI và test cases | Tài liệu thiết kế rõ ràng, vượt chuẩn `.agents/rules/vidkit-code-rules.md` |
| 3 | `incomplete/EPIC-051B*.md` & `incomplete/EPIC-051C*.md` | Bổ sung `### 1.3..4.3` & `## 6` dựa trên thiết kế đã chốt và đặt `Readiness: Ready` | Hai task triển khai sẵn sàng cho người thực thi |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu thiết kế đụng tới hợp đồng công khai đã khóa của `timeline.json` hoặc `pack.json`, tạo thêm một `D-nnn` đề xuất trình Owner trước khi mở `Ready` cho `EPIC-051B/C`.
- **Stop conditions:** Dừng báo Owner nếu phát hiện `ffmpeg` / `OpenCV` ở môi trường hiện tại không hỗ trợ bước khung `1 fps` đồng bộ với filter graph audio.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/` | Tài liệu thiết kế đặc tả `BP-08` lint, `--draft-fps 1` và `safezone` |
| `incomplete/EPIC-051B*.md`, `incomplete/EPIC-051C*.md` | Chuyển trạng thái sang `Ready` với hợp đồng đủ `DoR-1..DoR-7` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python .github/scripts/check_docs.py` | Tài liệu thiết kế không lỗi liên kết, ID hoặc cấu trúc (`exit 0`) | `check_docs.py` OK; [DESIGN_BP08_DRAFT1FPS.md](../../../../tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md) v0.3 | Đạt |
| 2 | `python .github/scripts/check_docs.py` | `EPIC-051B` và `EPIC-051C` đạt kiểm định `DoR-1..DoR-7` | `EPIC-051B/C` đã `Ready`, đủ §1.3–4.3 và §6; `check_docs.py` OK | Đạt |

- **Independent review:** Completed — hai vòng, tác nhân ngữ cảnh mới (D-070): vòng 1 *PASS WITH FIXES* (`3` chặn), vòng 2 *PASS WITH FIXES* (`1` chặn: số vùng an toàn sai đơn vị); mọi mục đã sửa ở v0.3, nhật ký ở §10 của thiết kế. Độc lập về ngữ cảnh, không độc lập về mô hình.

## Notes (written when done)
- Thiết kế v0.3 ở `tools/vidkit/docs/DESIGN_BP08_DRAFT1FPS.md`; chọn `OPT-A`; mọi luật mới mặc định `warning`; **không đổi** `bed_below_db`/`bed_default_db` (sẽ làm hỏng mọi bản dựng `AMN-13`).
- Phát hiện cho Owner: (1) `VK-180`, `VK-181` đã bị `EPIC-050C/B` (Done) giữ nhưng `SPEC.md` và mã trên `main` không có hàng/lớp nào, nên vùng an toàn dùng `VK-182`; (2) diễn giải "`15%`" của `BP-08` là giới hạn `7,0 s`, không phải tỉ lệ; (3) `D-234` không cho số `16:9`, nên số góc nhãn thời lượng chưa có (Unknown — hỏi Owner); (4) `DATA_ALLOWLIST` cần Owner duyệt khi `EPIC-051B` thêm dataclass.
- Đã thêm 5 hàng thuật ngữ vào Vocabulary §4.
