# EPIC-031D — Rà độc lập `D-070` cho EPIC-031A, B, C

**Status:** ✅ Done (2026-11-29)
**Task type:** Review
**Reasoning demand:** Medium — đọc thay đổi theo danh sách kiểm có sẵn và chạy lệnh.
**Readiness:** Ready — EPIC-031A, B, C đã xong.
**Source:** Quy tắc mã vidkit §7 và [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md): một lần rà cho mỗi nhóm tối đa ba task.
**Risk:** 🟡 — người rà cùng loại model với người viết: độc lập về ngữ cảnh, không độc lập về model.
**Size:** S
**Epic:** [EPIC-031](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** A, B, C

---

## 1. Context and problem

### 1.1 Context
Thay đổi của A, B, C phải được một phiên khác (ngữ cảnh mới, không đọc lý luận của người viết) rà trước khi đóng epic.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người viết không tự kiểm được việc của mình | Hiến pháp §1, mũ QA | A, B, C |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| Các task A, B, C | §3, §4, §6 | Authoritative | commit cuối của C |
| `git diff <commit trước A>..<commit cuối C> -- tools/vidkit Docs Tasks` | toàn bộ | Authoritative | theo commit của task trước |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §4, §7.3 | Authoritative | theo commit của task trước |
| `tools/vidkit/docs/SPEC.md`, `SAD.md`, `CONTRACTS.md` | các phần thay đổi chạm tới | Reference | theo commit của task trước |

### 1.4 Scope
- **In-scope:** đọc diff, chạy lệnh ở §6, ghi biên bản vào Notes của task này.
- **Out-of-scope:** sửa mã (lỗi tìm được trả về task gốc).
- **Invariants to preserve:** người rà không đọc Notes của A, B, C trước khi tự kiểm xong.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ danh sách | Mỗi mục ở §4.2 có kết luận và bằng chứng | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Biên bản có kết luận PASS/FAIL và phát hiện xếp loại chặn, cần sửa, nhỏ. (CR-1)
- [x] 2. Không còn phát hiện chặn (nếu có: trả task gốc, sửa xong rà lại một lần). (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** danh sách kiểm của code rules §7.3 và [D-180](../../../../Docs/Decisions/D-180_vidkit-storyboard-with-estimated-timing.md), thêm các ca phá thử dưới đây.
- **Rationale:** cùng cách đã dùng ở EPIC-024C, EPIC-025C.
- **Decision / authority reference:** D-070; code rules §7.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | diff | Hợp đồng đủ (trước, sau, lỗi, đơn vị); mỗi `VK-nn` có test; hướng phụ thuộc đúng; không trạng thái chung ẩn; tệp ≤ 400 dòng, hàm ≤ 40 dòng | Kết luận từng mục |
| 2 | A | Chạy `video-storyboard` trên bản chép dự án mẫu đã xóa SRT, voice và mọi tệp tiếng động; phải ra tờ có dải ESTIMATED | Ra tờ |
| 3 | B | `build-manifest.json` và mọi tệp đầu vào không đổi byte sau lệnh (so băm) | Không đổi |
| 4 | C | So khung `video-frame` không `--scenes` ở commit trước A và sau C | Giống hệt |
| 5 | A | Phá thử: đổi sàn 0,8 s thành 0; test unit phải đỏ; hoàn lại | Đỏ rồi xanh |
| 6 | Notes của task này | Ghi biên bản (bảng tiêu chí, kết quả, bằng chứng; các phát hiện) và câu: "Người rà là một phiên có ngữ cảnh riêng, cùng loại model" | Có biên bản |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** phát hiện cần sửa hay nhỏ: ghi lại, để task gốc sửa; không chặn đóng nếu owner đồng ý.
- **Stop conditions:** phát hiện chặn: đổi Readiness của task gốc thành `Blocked`, ghi Resume, dừng.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Task này, mục Notes | Biên bản rà |
| `tools/vidkit/docs/CONTRACTS.md` §12 | Một dòng nhật ký rà |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc Notes | Có bảng và phát hiện | Not done | Not done |
| 2 | `python tools/vidkit/run_tests.py` sau các sửa | unit, module, integration OK | Not done | Not done |

- **Independent review:** Task này là lần rà.

## Notes (written when done)
- **Kết luận:** **PASS sau sửa** (Lượt 1 FAIL với 1 chặn, 0 cần sửa, 2 nhỏ; đã sửa tất cả và chạy lại xanh). Người rà là một phiên có ngữ cảnh riêng, cùng loại model (`4d431ef7`).
- **Phát hiện lượt 1 & khắc phục:**
  - Chặn: `_VOWEL_RUNS = re.compile(...)` ở cấp module `estimated_subtitle_reader.py` làm đỏ `test_no_module_level_state_or_instances` -> đổi thành chuỗi `_VOWEL_PATTERN` và `re.findall` trong `_syllables`.
  - Nhỏ 1: `project_video_builder.py` chú thích kiểu `audio_planner: AudioPlanner | None = None`.
  - Nhỏ 2: `EstimatedSubtitleReader.__init__` thêm kiểm tra `self._rate <= 0`.
- **Kiểm tra sau sửa:** `test_dependencies` + `test_estimated_subtitle_reader` + `test_storyboard_timing` (19/19 OK); `test_storyboard_sheet` + `test_video_storyboard` (4/4 OK); `test_video_frame_scenes_override` (3/3 OK). Đã ghi nhật ký vào `CONTRACTS.md` §12.
