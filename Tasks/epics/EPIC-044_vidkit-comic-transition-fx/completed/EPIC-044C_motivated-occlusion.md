# EPIC-044C — Cửa hoặc cột che hình để chuyển cảnh đúng trục

**Status:** ✅ Done (2026-12-09)\
**Task type:** Execution\
**Reasoning demand:** High\
**Readiness:** Ready\
**Risk:** 🟡 — matte đúng trục có thể chưa có; có thể giữ cut\
**Size:** M\
**Source:** [EPIC-044](../README.md)\
**Epic:** [EPIC-044](../README.md)\
**Gate:** Implement\
**Depends on:** [044A](../completed/EPIC-044A_design-fx-contract.md) (done)

## 1. Context and problem

### 1.1 Context
Cue TR-09 và TR-23 cho phép che hình bằng cửa hoặc cột nếu có matte và đúng trục, nếu không thì giữ cut theo âm.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Chưa biết cấu hình có sẵn có đủ để một tiền cảnh có alpha che hình qua điểm cắt. | Chưa có A/B trên cùng thoại và cue âm. | [EPIC-044 README](../README.md) §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [comic.md](../../../../tools/vidkit/docs/modules/comic.md) | §4.6 | Authoritative | 2026-12-09, contract 044A |
| [timeline v2.14](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/timeline.dynamic-editing.v2.14-slow-holds.json) | cue TR-09, TR-23 | Reference | v2.14 |
| [transitions.py](../../../../tools/vidkit/vidkit/fx/impl/transitions.py) | `Wipe` | Reference | HEAD đầu task |
| [Storyboard Pilot 01](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md) | §5.7 TR-09, TR-23 | Reference | cue sheet v2.14 |
| [Vidkit code rules](../../../../.agents/rules/vidkit-code-rules.md) | §1 to §6 | Authoritative | 2026-12-09 |

### 1.4 Scope
- **In-scope:** Fixture tổng hợp (Pillow): hai ảnh và một tiền cảnh alpha giả cột; dựng A (hard cut) và B (tiền cảnh qua điểm cắt) bằng cấu hình có sẵn; ghi quyết định tích hợp; API opt-in chỉ khi có giới hạn tái hiện được.
- **Out-of-scope:** Thay renderer, thêm gói thư viện, tạo hoặc sinh lại artwork (chỉ ảnh tổng hợp bằng Pillow cho fixture), sửa timeline production (thuộc [044F](../incomplete/EPIC-044F_migrate-pilot-timeline.md)).
- **Invariants to preserve:** Timeline cũ dựng ra từng điểm ảnh như trước; mỗi tệp tối đa 400 dòng, mỗi hàm tối đa 40 dòng; lớp trừu tượng ở `contracts/`, cài đặt ở `impl/`; mọi `VK-nn` loại B có test nêu tên; khóa mới vào danh mục khóa (`VK-98`); lỗi có `fix`.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Tiền cảnh phủ kín vùng đổi hình ở khung cắt | Kiểm bằng `video-frame --join`: không còn điểm ảnh của cảnh cũ lộ ở khung cắt | PRB-1 |
| CR-2 | Điểm cắt đúng cue âm | Lệch tối đa 1 khung | PRB-1 |

## 3. Acceptance criteria
- [x] 1. (CR-1) Có clip hoặc khung chứng minh occlusion trên foreground và đối chiếu với cut cùng thoại và cue âm.
- [x] 2. (CR-2) Ghi cấu hình dùng được, giới hạn, quyết định tích hợp; nếu có API mới thì có test qua JSON.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Thử cấu hình sẵn có trước: tiền cảnh alpha bằng `comic-motion` `slide_in` hoặc `keys` của lớp, nền cut cứng theo âm; chỉ thêm API nếu fixture chỉ ra giới hạn.
- **Rationale:** Tiêu chí rẽ nhánh C trong contract; tránh thêm API khi cấu hình đủ.
- **Decision / authority reference:** [EPIC-044 README](../README.md) §2 (phạm vi do Owner chốt) và contract [comic.md §4.6](../../../../tools/vidkit/docs/modules/comic.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/tests/integration/project/` (fixture mới) | dựng project A (cut) và B (tiền cảnh) | hai project chạy được |
| 2 | `video-frame --join` | so khung quanh điểm cắt | bằng chứng CR-1, CR-2 |
| 3 | `tools/vidkit/docs/USAGE.md`, `comic.md` §4.6 | ghi JSON mẫu, cách đăng ký matte, quyết định | tài liệu |
| 4 | (chỉ nếu giới hạn) `vidkit/comic/` | API opt-in và test | test qua |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu B kém hơn cut hoặc không có matte đúng trục thì giữ cut cho Pilot và ghi matte cần bổ sung.
- **Stop conditions:** Dừng và ghi vào Resume khi: contract 044A mâu thuẫn với code (trả về 044A, không tự sửa); phải thêm gói thư viện; một thay đổi làm đổi pixel của fixture legacy ngoài ý muốn.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/tests/`, `docs/` | fixture, ví dụ JSON, quyết định |
| (nếu cần) `vidkit/comic/` | API opt-in |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `video-frame --join` trên fixture | tiền cảnh che kín ở khung cắt | [Khung 0,6 đến 1,4 s](../../../../Docs/Evidence/EPIC-044/044C_slab-occlusion-0.6-1.4s.png), `test_epic044c_slab_hides_the_cut_and_the_pictures_show_either_side`, 2026-12-09 | Pass |
| 2 | `cd tools/vidkit && python3 run_tests.py --module comic project` | test qua | `test_epic044c_occlusion_json.py` (2 test), toàn bộ `run_tests.py --full` xanh, 2026-12-09 | Pass |

- **Independent review:** Pending fresh reviewer context, thực hiện trong [044E](../incomplete/EPIC-044E_verify-and-handoff.md).

## Notes (written when done)

- Quyết định tích hợp: **không thêm API**. Cấu hình có sẵn đủ: tấm `comic-motion` có alpha cỡ canvas với `keys`, tách đôi tại chỗ cắt vì `TL-06`; điểm cắt giữ nguyên là biên clip nên không lệch cue âm (0 khung).
- Giới hạn: `t` của khóa tính từ đầu cảnh; matte thật (cột hoặc cửa đúng trục) chưa có, fixture dùng tấm tổng hợp bằng Pillow. Pilot: chỉ dùng nếu 044F có matte; không thì giữ cut (TR-09, TR-23).
- Chưa có người rà độc lập (044E).
