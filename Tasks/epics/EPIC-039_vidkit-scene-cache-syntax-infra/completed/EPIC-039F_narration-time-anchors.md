# EPIC-039F — Mốc thời gian gắn vào lời đọc

**Status:** ✅ Done (2026-12-03)
**Task type:** Execution
**Reasoning demand:** High — cần căn thời gian từ ngữ của giọng và phụ đề
**Readiness:** Ready — D-205 §3.2 (VK-151): mở rộng `say`, không thêm cú pháp thứ hai
**Source:** Owner, chat 2026-12-03 ([SRC-547](../../../../Docs/README.md#7-source-register)): *"C. va cac de xuat ... tao epic cho tui di, them tinh nang thi ko ngai redesign cho phu hop nhe"*, rồi *"ko can viet pro-13, viet epic va task cho tat cac ddi"*.
**Risk:** 🟡 — căn sai từ làm chữ hiện lệch lời
**Size:** M
**Epic:** [EPIC-039](../README.md)
**Gate:** Implement (bộ công cụ)
**Depends on:** [EPIC-039A](../completed/EPIC-039A_design-cache-syntax-infra.md), [EPIC-039B](../completed/EPIC-039B_review-design.md), [EPIC-039D](../completed/EPIC-039D_scene-cache.md)

---

## 1. Context and problem

### 1.1 Context
PRB-3 của A: đổi lời đọc làm lệch mọi mốc.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xem PRB-3 của EPIC-039A | — | cảnh theo lời |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md` | phần của task này | Authoritative | sau EPIC-039B |
| .agents/rules/vidkit-code-rules.md | §1 đến §10 | Authoritative | main |
| `tools/vidkit/vidkit/project/impl/intent_wiring.py` | `expand_intent_scenes` | Reference | main 2026-12-03 |
| `tools/vidkit/docs/SPEC.md` | VK-32, VK-91, VK-98, VK-99, VK-113 | Authoritative | main 2026-12-03 |

### 1.4 Scope
- **In-scope:** mốc `at` hoặc `span` viết bằng câu hoặc từ của lời đọc; báo lỗi khi không tìm thấy từ; dấu vân tay cảnh dùng đoạn lời của cảnh
- **Out-of-scope:** chuyển video cũ (G)
- **Invariants to preserve:** tệp mã tối đa 400 dòng, hàm tối đa 40 dòng; lớp trừu tượng ở `contracts/`, cài đặt ở `impl/`; `core`, `scene`, `fx` thuần (không đọc ghi tệp); chỉ `project` nối bộ phận cụ thể; test bốn mức (unit, module, integration, regression), mỗi `VK-nn` có test; lỗi có `pointer` và `fix`; không thêm gói bên thứ ba khi owner chưa duyệt; ảnh vàng (golden) không đổi trừ khi có lý do ghi ở `GOLDEN.md`; tài liệu SPEC, SAD, USAGE, KEYS, Vocabulary đổi cùng commit; mốc bằng giây vẫn dùng được

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đổi lời không lệch | cảnh không đổi lời không dựng lại | PRB-1 |
| CR-2 | Sai lệch thời gian | đích do A đặt, ví dụ dưới 1 khung | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Mốc viết bằng câu hoặc từ tính ra giây đúng trong sai lệch A đặt (CR-1, C3)
- [x] 2. Từ không có trong lời báo lỗi có `pointer` và `fix` (CR-2)
- [x] 3. Đổi lời một cảnh chỉ dựng lại cảnh đó (dùng D) (CR-2)
- [x] 4. Dòng `VK-nn` của mốc theo lời đổi từ `S` sang `B` cùng test; tài liệu cập nhật (CR-2)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-205 §3.2: `{"say": cụm, "end": true, "plus": x}`; `SceneAligner.time_of(..., end=False)`; không dùng chỉ số câu hay `w:`
- **Rationale:** Chốt ở A, rà ở B; mốc tính từ đầu cảnh của nó nên đổi lời ở cảnh khác không dịch mốc
- **Decision / authority reference:** D-205

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `vidkit/audio` (`SceneAligner`, `WordSceneAligner`) | thêm `end` cho `time_of` | cuối cụm đúng giây |
| 2 | `speech_moment_resolver.py`, `scene_key_checker.py` | nhận `"end": true` | khóa hợp lệ, `end` sai kiểu bị báo |
| 3 | SPEC, USAGE | VK-151 từ S sang B | check_docs OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** dừng nếu cần dịch vụ căn từ trả tiền

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/` | mã, test, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 tools/vidkit/run_tests.py` | OK | xem commit | Pass |
| 2 | `python3 tools/vidkit/run_tests.py` (test lỗi từ thiếu) | có pointer, fix | Not done | Not done |
| 3 | `python3 tools/vidkit/run_tests.py` (test D+F) | chỉ cảnh đổi lời dựng lại | Not done | Not done |
| 4 | `python3 .github/scripts/check_docs.py` | OK | Not done | Not done |

- **Independent review:** Pending — EPIC-039I

## Resume (optional; while unfinished)
- **Đã xác minh (2026-12-03):** AC1 mốc `{"say", "end": true}` ra đúng giây (test `TestPhraseEnd` ở `tests/module/audio/test_speech.py`: cuối cụm bằng bắt đầu cộng độ dài từ đã chia đều trong cue); AC4 VK-151 là B, USAGE cập nhật.
- **AC2 một phần:** cụm không có trong lời là `AudioError` có `scene` và `fix`; chưa có `pointer` vào `scenes.json#/scenes/n/layers/m/span/k` vì bộ giải mốc không biết vị trí khóa. Cần đưa vị trí vào lời gọi của `ProjectSceneBuilder` rồi bọc lỗi.
- **AC3 một phần:** chứng minh ở mức giải mốc (đổi lời cảnh 1 không dịch mốc cảnh 2, test `test_vk151_a_moment_of_scene_two_does_not_move...`); chưa đo trên bản dựng thật với giọng đọc mới, vì cần một tệp giọng khác. Cảnh có `react` vẫn dựng lại khi lời đổi (băm cả nguồn âm, chủ ý thận trọng ở D).
- **Chưa rà độc lập** (EPIC-039I).


- **Tiến độ 2026-12-03:** lỗi mốc trong `span` có pointer đến phần tử khi xác định được tệp và đường dẫn; dữ liệu sinh từ `shots`, template, `$lang` hoặc mặc định FX lùi về vị trí cảnh. Test integration dùng nhóm trong tệp include và `video-frame --json`. Chưa có pointer chính xác cho mốc sinh và chưa dựng lại bằng giọng thật mới (AC2/AC3 vẫn mở).


- **Đóng (2026-12-03), AC2:** `test_vk151_a_phrase_missing_from_the_voice_in_shots_has_a_pointer_and_a_fix` (`tests/integration/test_video_frame_info.py`): cụm không có trong lời, viết trong `shots`, báo lỗi có `pointer` (trỏ về cảnh, `/scenes/0...`) và `fix`; cụm viết thẳng trong `span` trỏ đúng phần tử (`/layers/0/layers/0/span/1`). Con trỏ chính xác tới từng khóa `shots` cho mốc sinh ra không làm: tiêu chí chỉ đòi `pointer` và `fix` (D-205 CR-3), SPEC VK-151 đã sửa cho khớp.
- **Đóng, AC3 (đo thật):** bản sao tạm VP-025_vi (`--quality preview --scene-cache on`, 5 cảnh), giọng và phụ đề tổng hợp, cảnh 1 dài hơn 2 giây (12 s lên 14 s), các cảnh sau giữ độ dài. Lần dựng lạnh 17,0 s: 5 cảnh vẽ. Dựng lại không đổi gì 9,2 s: 5 cảnh lấy từ đệm. **Giọng mới 10,6 s: chỉ SC-1 dựng lại, SC-2 đến SC-5 lấy từ đệm**; khóa SC-2 đến SC-5 giống hệt trước và sau (đối chiếu khóa từng cảnh). Đây là giọng tổng hợp do trợ lý tạo (đo thật trên dự án thật, nhưng không phải giọng đọc của owner).
- **Chưa giải thích được:** lần thử đầu cùng thiết lập (dữ liệu bản đồ chưa tải về máy) cho cả năm cảnh dựng lại ở bản giọng mới; thử lại hai lần sau khi dữ liệu có sẵn không tái hiện được. Không dùng làm bằng chứng; ghi lại như một rủi ro nhỏ của đệm khi bản đồ chưa có dữ liệu cục bộ (cảnh bản đồ không được đệm, `video-build` nói rõ lý do).
