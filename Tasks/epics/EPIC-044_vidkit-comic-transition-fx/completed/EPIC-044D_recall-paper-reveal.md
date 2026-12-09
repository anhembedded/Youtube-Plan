# EPIC-044D — Recall mở đáp án đúng lúc và giữ đủ thời gian đọc

**Status:** ✅ Done (2026-12-09)\
**Task type:** Execution\
**Reasoning demand:** High\
**Readiness:** Ready\
**Risk:** 🟡 — peel có thể làm dịch chữ hoặc lộ đáp án sớm\
**Size:** M\
**Source:** [EPIC-044](../README.md)\
**Epic:** [EPIC-044](../README.md)\
**Gate:** Implement\
**Depends on:** [044A](../completed/EPIC-044A_design-fx-contract.md) (done)

## 1. Context and problem

### 1.1 Context
TR-32: câu hỏi, hold ổn định, rồi paper peel hoặc ink reveal đáp án, giữ đọc, lật card kế; không đếm ngược.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Chưa biết cấu hình có sẵn có đủ để reveal đáp án đúng cue mà không dịch chữ. | Chưa có A/B trên khung Recall. | [EPIC-044 README](../README.md) §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [comic.md](../../../../tools/vidkit/docs/modules/comic.md) | §4.6 | Authoritative | 2026-12-09, contract 044A |
| [VK-170](../../../../tools/vidkit/docs/modules/comic.md) | §4.5 `split_keys` | Reference | HEAD đầu task |
| [Storyboard Pilot 01](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md) | §5.7 TR-32 | Reference | cue sheet v2.14 |
| [Vidkit code rules](../../../../.agents/rules/vidkit-code-rules.md) | §1 to §6 | Authoritative | 2026-12-09 |

### 1.4 Scope
- **In-scope:** Fixture hai ảnh (câu hỏi, đáp án) với `diagonal_split` `split_keys` làm peel 6–10 khung rồi hold; kiểm đáp án chỉ hiện sau cue; ghi quyết định tích hợp; API opt-in chỉ khi có giới hạn.
- **Out-of-scope:** Thay renderer, thêm gói thư viện, tạo hoặc sinh lại artwork (chỉ ảnh tổng hợp bằng Pillow cho fixture), sửa timeline production (thuộc [044F](../incomplete/EPIC-044F_migrate-pilot-timeline.md)).
- **Invariants to preserve:** Timeline cũ dựng ra từng điểm ảnh như trước; mỗi tệp tối đa 400 dòng, mỗi hàm tối đa 40 dòng; lớp trừu tượng ở `contracts/`, cài đặt ở `impl/`; mọi `VK-nn` loại B có test nêu tên; khóa mới vào danh mục khóa (`VK-98`); lỗi có `fix`.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đáp án chỉ hiện sau cue | khung trước cue không chứa điểm ảnh của ảnh đáp án | PRB-1 |
| CR-2 | Chữ không dịch | vùng chữ đáp án giống từng điểm ảnh sau peel | PRB-1 |

## 3. Acceptance criteria
- [x] 1. (CR-1) Có fixture peel đúng cue và hold đủ thời gian đọc.
- [x] 2. (CR-2) Ghi cấu hình dùng được hoặc API opt-in kèm lý do; test qua JSON nếu có API.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Dùng `diagonal_split` với `split_keys` (`VK-170`) làm peel; chỉ thêm API nếu fixture chỉ ra giới hạn.
- **Rationale:** Tái dùng đường có sẵn trước (tiêu chí rẽ nhánh D).
- **Decision / authority reference:** [EPIC-044 README](../README.md) §2 (phạm vi do Owner chốt) và contract [comic.md §4.6](../../../../tools/vidkit/docs/modules/comic.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/tests/integration/project/` (fixture mới) | dựng project Recall: hold, peel, hold | project chạy được |
| 2 | `video-frame --at` | khung trước, giữa, sau cue | bằng chứng CR-1, CR-2 |
| 3 | `docs/USAGE.md`, `comic.md` §4.6 | JSON mẫu và quyết định | tài liệu |
| 4 | (chỉ nếu giới hạn) `vidkit/comic/` | API opt-in và test | test qua |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu cấu hình sẵn có làm dịch chữ, ghi giới hạn và thêm API opt-in; vẫn giữ `TPL-04`.
- **Stop conditions:** Dừng và ghi vào Resume khi: contract 044A mâu thuẫn với code (trả về 044A, không tự sửa); phải thêm gói thư viện; một thay đổi làm đổi pixel của fixture legacy ngoài ý muốn.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/tests/`, `docs/` | fixture, ví dụ JSON, quyết định |
| (nếu cần) `vidkit/comic/` | API opt-in |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `video-frame --at` trên fixture | đáp án chỉ hiện sau cue | [Tờ khung peel](../../../../Docs/Evidence/EPIC-044/044D_recall-peel.png), `test_epic044d_answer_appears_only_after_the_cue_and_text_does_not_move_after_the_peel`, 2026-12-09 | Pass |
| 2 | `cd tools/vidkit && python3 run_tests.py --module comic project` | test qua | cùng test: khung sau peel giống từng điểm ảnh, đáp án đứng yên dưới mặt nạ, 2026-12-09 | Pass |

- **Independent review:** Pending fresh reviewer context, thực hiện trong [044E](../incomplete/EPIC-044E_verify-and-handoff.md).

## Notes (written when done)

- Quyết định tích hợp: **không thêm API**; `diagonal_split` với `split_keys` (`VK-170`) làm peel, hold sau peel bằng độ dài clip.
- Peel 0,25 đến 0,4 s (6 đến 10 khung ở 24 khung/giây). Fixture dùng ảnh phẳng; chữ đáp án thật và TPL-04 chưa thử (044F).
- Chưa có người rà độc lập (044E).
