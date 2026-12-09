# EPIC-044B — Inset giữ đúng bố cục nội dung khi di chuyển

**Status:** ✅ Done (2026-12-09)\
**Task type:** Execution\
**Reasoning demand:** High\
**Readiness:** Ready\
**Risk:** 🟡 — đổi pixel của timeline cũ nếu mặc định sai\
**Size:** M\
**Source:** [EPIC-044](../README.md)\
**Epic:** [EPIC-044](../README.md)\
**Gate:** Implement\
**Depends on:** [044A](../completed/EPIC-044A_design-fx-contract.md) (done)

## 1. Context and problem

### 1.1 Context
Ca tái hiện của 044A cho thấy inset chỉ là lỗ nhìn vào ảnh đăng ký theo canvas ([bằng chứng](../../../../Docs/Evidence/EPIC-044/044A_inset-canvas-crop-repro.png)). Cue TR-20 và TR-24 cần ảnh nằm trong panel và đi cùng panel.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Ảnh không bám hệ tọa độ panel khi panel di chuyển hoặc đổi cỡ. | `_draw_polygon_panel` kéo ảnh ra cỡ canvas rồi cắt bằng mặt nạ. | [EPIC-044 README](../README.md) §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [comic.md](../../../../tools/vidkit/docs/modules/comic.md) | §4.6 | Authoritative | 2026-12-09, contract 044A |
| [inset_panel.py](../../../../tools/vidkit/vidkit/comic/impl/inset_panel.py) | `InsetPanelLayer` | Reference | HEAD đầu task |
| [polygon_panel.py](../../../../tools/vidkit/vidkit/comic/impl/polygon_panel.py) | `_draw_polygon_panel` | Reference | HEAD đầu task |
| [comic_factories.py](../../../../tools/vidkit/vidkit/project/impl/comic_factories.py) | `ComicPanelFactory`, `_panel_spec` | Reference | HEAD đầu task |
| [Fixture ca tái hiện](../../../../Docs/Evidence/EPIC-044/044A_inset-repro-make.py) | script tạo project | Reference | 044A |
| [Storyboard Pilot 01](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md) | §5.7 TR-20, TR-24 | Reference | cue sheet v2.14 |
| [Vidkit code rules](../../../../.agents/rules/vidkit-code-rules.md) | §1 to §6 | Authoritative | 2026-12-09 |

### 1.4 Scope
- **In-scope:** Khóa `placement`, `focal`, `zoom` (`VK-175`) và `enter_scale`, `exit_seconds`, `exit_offset`, `exit_scale` (`VK-176`) cho `comic-panel` `kind: "inset"`: `PanelSpec`, `InsetPanelLayer`, `ComicPanelFactory`, danh mục khóa, `SPEC.md`, `comic.md`, test.
- **Out-of-scope:** Thay renderer, thêm gói thư viện, tạo hoặc sinh lại artwork (chỉ ảnh tổng hợp bằng Pillow cho fixture), sửa timeline production (thuộc [044F](../incomplete/EPIC-044F_migrate-pilot-timeline.md)).
- **Invariants to preserve:** Timeline cũ dựng ra từng điểm ảnh như trước; mỗi tệp tối đa 400 dòng, mỗi hàm tối đa 40 dòng; lớp trừu tượng ở `contracts/`, cài đặt ở `impl/`; mọi `VK-nn` loại B có test nêu tên; khóa mới vào danh mục khóa (`VK-98`); lỗi có `fix`.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Ảnh và viền không méo, chủ thể giữ chỗ trong panel | Tỉ lệ ảnh một hệ số; chấm đỏ ở `focal` nằm ở tâm panel (±1 điểm ảnh) ở 3 trạng thái | PRB-1 |
| CR-2 | Mặc định không đổi | Khung của fixture legacy giống từng điểm ảnh trước và sau | PRB-1 |

## 3. Acceptance criteria
- [x] 1. (CR-1) Fixture ảnh thường: panel mở, di chuyển, thu; chủ thể giữ ở tâm panel ở ít nhất 3 trạng thái; ảnh không méo.
- [x] 2. (CR-2) Fixture legacy cho kết quả giống từng điểm ảnh, có regression test qua đường JSON.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Thêm placement opt-in vào `InsetPanelLayer`: với `placement: "panel"` cắt ảnh theo khung bao polygon tại `t` (cover, `focal`, `zoom`) rồi dùng mặt nạ polygon và viền cũ; hình học mở/thu bằng `enter_scale` và `exit_*` nội suy `SmoothStep`.
- **Rationale:** Giữ mặc định `canvas` nên timeline cũ không đổi (CR-2); một lớp, không đổi renderer.
- **Decision / authority reference:** [EPIC-044 README](../README.md) §2 (phạm vi do Owner chốt) và contract [comic.md §4.6](../../../../tools/vidkit/docs/modules/comic.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `vidkit/comic/models/comic_types.py` `PanelSpec` | thêm `placement`, `focal`, `zoom`, `enter_scale`, `exit_seconds`, `exit_offset`, `exit_scale` kèm kiểm tra | khóa sai báo `ComicError` có `fix` |
| 2 | `vidkit/comic/impl/polygon_panel.py` | thêm hàm vẽ theo khung bao (cắt vùng nguồn rồi resize) | ảnh phủ kín khung bao, không méo |
| 3 | `vidkit/comic/impl/inset_panel.py` | `panel_polygon` thêm scale và exit; `draw` chọn đường vẽ theo `placement` | `video-frame --info` đo hộp theo `t` |
| 4 | `vidkit/project/impl/comic_factories.py`, `vidkit/project/models/fx_keys_comic.py` | nối khóa JSON và danh mục khóa | `video-describe comic-panel` có khóa mới |
| 5 | `tools/vidkit/tests/` | unit (hình học), module (vẽ), integration (JSON qua `video-frame`), regression legacy | test qua |
| 6 | `docs/SPEC.md`, `docs/modules/comic.md` | thêm `VK-175`, `VK-176` loại B | traceability xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu ghi nhận `SplitAttentionRule` hoặc test cũ đổi kết quả, giữ `placement: "canvas"` làm mặc định và sửa phần mới, không sửa test cũ.
- **Stop conditions:** Dừng và ghi vào Resume khi: contract 044A mâu thuẫn với code (trả về 044A, không tự sửa); phải thêm gói thư viện; một thay đổi làm đổi pixel của fixture legacy ngoài ý muốn.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/comic/`, `vidkit/project/` | placement và hình học mở/thu |
| `tools/vidkit/tests/` | test bốn tầng cho `VK-175..176` |
| `tools/vidkit/docs/` | SPEC, comic.md, USAGE (ví dụ JSON) |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python3 run_tests.py --module comic project` và `video-frame --at` trên fixture | 3 trạng thái, chấm đỏ ở tâm panel | [Khung sau](../../../../Docs/Evidence/EPIC-044/044B_inset-panel-placement-after.png), test `test_vk175_panel_placement_keeps_subject_at_panel_centre_while_moving`, 2026-12-09 | Pass |
| 2 | `cd tools/vidkit && python3 run_tests.py --module comic project` (test regression legacy) | điểm ảnh giống bản trước | `test_regression_vk175_explicit_canvas_equals_omitted_key`, `test_vk176_defaults_do_not_change_the_legacy_polygon`, 2026-12-09 | Pass |

- **Independent review:** Pending fresh reviewer context, thực hiện trong [044E](../incomplete/EPIC-044E_verify-and-handoff.md).

## Notes (written when done)

- Cài đúng contract 044A: `placement`, `focal`, `zoom` (`VK-175`), `enter_scale`, `exit_*` (`VK-176`). Mặc định không đổi: polygon cũ bằng nhau từng số, khung JSON `placement: canvas` bằng khung bỏ khóa.
- Đã xem khung: chấm đỏ ở tâm panel ở 0,05 / 0,25 / 0,9 s, ô lưới vuông (không méo). Chưa có người rà độc lập (làm ở 044E).
- Giới hạn: ảnh artwork đăng ký theo canvas cũ phải dùng `placement: canvas` (mặc định) hoặc đổi `focal`/`zoom`; cue Pilot chọn khi migrate ở 044F.
