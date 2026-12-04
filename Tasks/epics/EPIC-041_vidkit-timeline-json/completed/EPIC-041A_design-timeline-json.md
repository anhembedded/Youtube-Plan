# EPIC-041A — Thiết kế `timeline.json`: yêu cầu `VK-nn`, thiết kế mô-đun, giản đồ, danh sách tệp phải đổi, rà soát độc lập

**Status:** ✅ Done (2026-12-04)
**Task type:** Design
**Reasoning demand:** High — đổi gốc thời gian của cả đường dựng; phải tìm mọi chỗ đang đọc giọng và phụ đề mà không phá kiến trúc
**Readiness:** Ready — đầu vào khóa ở D-211, D-212, D-213 và PRO-013 §2; không còn lựa chọn của owner
**Source:** Owner, chat 2026-12-04 (D-211, D-212, D-213)
**Risk:** 🔴 — thiết kế bỏ sót một chỗ đọc `.srt` thì B, C phải làm lại
**Size:** M — một tài liệu thiết kế, các dòng SPEC, một giản đồ JSON, hợp đồng B..G
**Epic:** [EPIC-041](../README.md)
**Gate:** De-risk
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Owner chọn timeline JSON làm gốc thời gian duy nhất cho video mới ([D-211](../../../../Docs/Decisions/D-211_vidkit-timeline-source-of-truth.md)), mỗi câu một tệp ([D-212](../../../../Docs/Decisions/D-212_voice-split-per-line-for-all-niches.md)), tệp riêng của kênh biên dịch xuống bộ vẽ hiện có ([D-213](../../../../Docs/Decisions/D-213_accept-pro013-timeline-epic.md)). Hôm nay độ dài cảnh lấy từ giọng và mốc `say` ([USAGE §4](../../../../tools/vidkit/docs/USAGE.md)).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Chưa biết hết chỗ nào trong mã lấy thời gian từ giọng, phụ đề, cue | Bỏ sót thì video dựng từ timeline vẫn lệch giọng hoặc thiếu phụ đề | PRO-013 PRB-1, CR-4 |
| PRB-2 | Chưa có hình dạng tệp chính thức và luật kiểm | B, C, D không có hợp đồng để làm | PRO-013 CR-1..CR-3 |
| PRB-3 | Chưa rõ mã mới đặt ở mô-đun nào mà không phá chiều phụ thuộc | Vi phạm kiểm kiến trúc | PRO-013 CR-5 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [PRO-013](../../../proposal/PRO-013.md) | §2.1 CR-1..CR-5, §2.2 hình dạng tệp và quy ước, §2.3, §4 | Authoritative | Accepted 2026-12-04 |
| [D-211](../../../../Docs/Decisions/D-211_vidkit-timeline-source-of-truth.md), [D-212](../../../../Docs/Decisions/D-212_voice-split-per-line-for-all-niches.md), [D-213](../../../../Docs/Decisions/D-213_accept-pro013-timeline-epic.md) | §3 | Authoritative | 2026-12-04 |
| `.agents/rules/vidkit-code-rules.md` | §1, §1b, §1c, §2, §3, §9, §10 | Authoritative | hiện hành |
| `tools/vidkit/docs/SPEC.md`, `SAD.md` §4, `CONTRACTS.md` | bảng `VK-nn` (cao nhất `VK-161`), khối xây dựng, cổng | Authoritative | `main` 2026-12-04 |
| `tools/vidkit/docs/modules/project.md`, `audio.md`, `qa.md`, `intent.md` | thiết kế hiện có | Reference | `main` 2026-12-04 |
| `tools/vidkit/vidkit/project/impl/project_video_builder.py`, `video_build_cli.py`, `speech_moment_resolver.py`, `vidkit/audio/` | luồng dựng, cue, mix, phụ đề | Reference | `main` 2026-12-04 |
| `Docs/VOCABULARY/README.md` | §4 | Authoritative | hiện hành |
| `Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/` | `assets/`, `long/06_VISUAL_STORYBOARD.md`, `long/06b_AUDIO_DESIGN.md` | Reference | 2026-12-04 |

### 1.4 Scope
- **In-scope:** `tools/vidkit/docs/modules/timeline.md` (mới, hoặc mục trong `project.md` nếu thiết kế chọn vậy); các dòng `VK-nn` mới trong `SPEC.md`; `SAD.md` §4 nếu thêm mô-đun; `docs/schema/timeline.schema.json`; Vocabulary §4; hợp đồng đủ DoR cho B, C, D (chuyển `Ready`), E, F, G (cập nhật).
- **Out-of-scope:** mã; video cũ; giao diện.
- **Invariants to preserve:** `core`, `scene`, `fx`, `intent`, `comic` thuần (không vào ra tệp); `project` là gốc lắp ghép duy nhất; tệp ≤ 400 dòng, hàm ≤ 40 dòng; cổng là `abc.ABC` trong `contracts/`; không gói mới; không hằng số của kênh trong lõi; mọi lỗi có `pointer` và `fix`; lint, mix `-14 LUFS`, hiệu ứng dùng lại, không bản sao.

## 2. Evaluation criteria
Dùng CR-1..CR-5 của [PRO-013](../../../proposal/PRO-013.md) §2.1.

## 3. Acceptance criteria
- [x] 1. Danh sách đầy đủ các tệp và hàm đang lấy thời gian từ giọng, phụ đề, cue, mốc `say`, mỗi mục ghi giữ, đổi hay bỏ ở đường mới (PRO-013 CR-4; đóng Unknown ở PRO-013 §1).
- [x] 2. Thiết kế: vị trí mô-đun, cổng và mô hình giá trị, luồng `timeline.json` → cảnh của bộ vẽ + danh sách âm thanh + phụ đề, sơ đồ Mermaid đã kiểm, kế hoạch test bốn mức (PRO-013 CR-4, CR-5).
- [x] 3. Hình dạng tệp chính thức (`timeline.schema.json`) và các quy ước: `start` số hoặc `after`/`with`, `duration`, `frame` (`box`, `focus`, `zoom`), `move`, thứ tự track, phụ đề từ `text`, quy ước bám lời (PRO-013 §2.2, CR-1..CR-3, D-212).
- [x] 4. Các dòng `VK-nn` mới trong SPEC, mỗi dòng có cách kiểm; ngưỡng so bản dài EN (độ dài, `LUFS`) cho task E.
- [x] 5. Hợp đồng B, C, D đủ DoR (`Ready`); E, F, G cập nhật đầu vào.
- [x] 6. Rà soát độc lập thiết kế, không còn lỗi chặn.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** OPT-B của PRO-013: tệp riêng của kênh, biên dịch xuống bộ vẽ hiện có.
- **Rationale:** dùng lại bộ vẽ, lint, mix (CR-5); một gốc thời gian (CR-4).
- **Decision / authority reference:** D-213.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/vidkit/**` | Tìm mọi chỗ đọc giọng, `.srt`, cue, `say`, độ dài cảnh từ giọng | Bảng AC1 |
| 2 | `docs/modules/timeline.md` | Viết thiết kế theo `.agents/templates/module-design.md` | AC2 |
| 3 | `docs/schema/timeline.schema.json` | Viết giản đồ và một ví dụ Pilot 01 hợp lệ | AC3 |
| 4 | `docs/SPEC.md`, `SAD.md`, Vocabulary §4 | Thêm `VK-nn`, khối, thuật ngữ | AC4 |
| 5 | `incomplete/EPIC-041B..G` | Điền DoR | AC5 |
| 6 | Rà soát độc lập | Người rà có ngữ cảnh riêng, ghi nhật ký ở §10 của thiết kế | AC6 |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** nếu bước 1 cho thấy đường mới cần một cổng mới của mô-đun khác, khai cổng ở mô-đun cần nó (quy tắc mã §2.1).
- **Stop conditions:** thiết kế cần gói mới, đổi lint hiện có, hay hạ ngưỡng chất lượng: dừng, hỏi owner.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/modules/timeline.md` | Thiết kế mới |
| `tools/vidkit/docs/schema/timeline.schema.json` | Giản đồ |
| `tools/vidkit/docs/SPEC.md`, `SAD.md`, `Docs/VOCABULARY/README.md` | `VK-nn`, khối, thuật ngữ |
| `incomplete/EPIC-041B..G` | Hợp đồng |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc bảng AC1 đối chiếu `grep -rnE "Cue\b\|cues\|subtitle\|srt\|say\|voice" tools/vidkit/vidkit` | Mọi tệp có kết quả `grep` đều có trong bảng hoặc ghi lý do bỏ | `timeline.md` §8 (142 tệp, bổ sung 8 tệp sau rà vòng 1) | Đạt |
| 2 | Đọc thiết kế; kiểm Mermaid theo `.agents/skills/execute-task/references/mermaid-validation.md` | Đủ mục, sơ đồ hợp lệ | `timeline.md` v0.3; Mermaid hợp lệ (công cụ kiểm 2026-12-04) | Đạt |
| 3 | `python3 -c "import json;json.load(open('tools/vidkit/docs/schema/timeline.schema.json'))"` và kiểm ví dụ | Giản đồ hợp lệ, ví dụ đạt | `jsonschema` Draft 2020-12: ví dụ và nháp Pilot 01 đạt; 6 bản lỗi bị từ chối | Đạt |
| 4 | `python3 .github/scripts/check_docs.py` | OK | `OK: 1446 Markdown files checked` | Đạt |
| 5 | `python3 .github/scripts/check_docs.py` (kiểm DoR) | B, C, D `Ready` đạt | Kết quả guard khi đóng task | Đạt |
| 6 | Nhật ký rà soát §10 của thiết kế | `0` lỗi chặn mở | `timeline.md` §10 vòng 1, vòng 2 | Đạt, với giới hạn ghi ở Notes |

- **Independent review:** hai vòng, mỗi vòng một tác tử mới chỉ đọc SPEC, SAD, quy tắc mã, thiết kế và mã; độc lập về ngữ cảnh, không độc lập về họ mô hình.

## Notes (written when done)
- Thiết kế [timeline.md](../../../../tools/vidkit/docs/modules/timeline.md) v0.3, giản đồ `timeline.schema.json` + ví dụ, VK-162..VK-169 (mức `S` đến khi cài), SAD, Vocabulary (`Edit*`).
- Rà soát: vòng 1 (v0.1) 4 chặn, 9 cần sửa, 6 nhỏ; vòng 2 (v0.2) 3 chặn, 7 cần sửa, 3 nhỏ; tất cả đã sửa. **Giới hạn:** hết hai vòng theo quy tắc mã §7; các điểm sửa của v0.3 do người viết đối chiếu mã, chưa người khác rà; rà cùng mã ở EPIC-041F.
- Thứ tự làm đổi so với lúc lập epic: B (mô-đun thuần) → D (luật, bảng; thuần) → C (nối `project`, gồm lệnh `video-timeline`), để không task nào cần chỗ giả.
- Nháp [timeline.json](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/timeline.json) của Pilot 01 (owner hỏi 2026-12-04): 75 clip, hợp lệ, giải thử `162.9 s`; chưa dựng được đến khi xong C.
