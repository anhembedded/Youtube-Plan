# EPIC-039E — Cú pháp cảnh: hiệu ứng có tên, một hệ đơn vị, trường `note`, mặc định ở gói

**Status:** 🟡 In progress (AC1 đến AC4 xong; chờ rà độc lập ở EPIC-039I)
**Task type:** Execution
**Reasoning demand:** Medium — đổi giản đồ nhưng giữ khóa cũ dùng được
**Readiness:** Ready — AC1, AC3, AC4 đã thực hiện; AC2 (một hệ đơn vị) bị chặn ở thiết kế, xem Resume
**Source:** Owner, chat 2026-12-03 ([SRC-547](../../../../Docs/README.md#7-source-register)): *"C. va cac de xuat ... tao epic cho tui di, them tinh nang thi ko ngai redesign cho phu hop nhe"*, rồi *"ko can viet pro-13, viet epic va task cho tat cac ddi"*.
**Risk:** 🟡 — đổi đơn vị làm lệch vị trí trong video cũ
**Size:** M
**Epic:** [EPIC-039](../README.md)
**Gate:** Implement (bộ công cụ)
**Depends on:** [EPIC-039A](../completed/EPIC-039A_design-cache-syntax-infra.md), [EPIC-039B](../completed/EPIC-039B_review-design.md), [EPIC-039D](../completed/EPIC-039D_scene-cache.md) (dấu vân tay tính trên dạng cảnh đã chuẩn hóa)

---

## 1. Context and problem

### 1.1 Context
Bảng vấn đề và bảng lớp nền: [README §1a](../README.md#1a-vấn-đề-đã-thấy-soát-mã-2026-12-03).
PRB-2 của A: hiệu ứng gọi bằng số, pixel trộn tỉ lệ, mặc định lặp.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xem PRB-2 của EPIC-039A | — | lỗi AI viết cảnh |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md` | phần của task này | Authoritative | sau EPIC-039B |
| .agents/rules/vidkit-code-rules.md | §1 đến §10 | Authoritative | main |
| `tools/vidkit/vidkit/project/models/scene_keys.py` | `FX_KEYS`, `KeySpec` | Reference | main 2026-12-03 |
| `tools/vidkit/vidkit/project/impl/intent_wiring.py` | `expand_intent_scenes` | Reference | main 2026-12-03 |
| `tools/vidkit/docs/SPEC.md` | VK-32, VK-91, VK-98, VK-99, VK-113 | Authoritative | main 2026-12-03 |

### 1.4 Scope
- **In-scope:** tên cho mọi FX (số cũ vẫn dùng được), một hệ đơn vị cho vị trí và cỡ, `note` ở cảnh và lớp, mặc định kiểu chữ và khung ở `pack.defaults`; giản đồ, KEYS, danh mục khóa
- **Out-of-scope:** mốc theo lời (F), chuyển video cũ (G)
- **Invariants to preserve:** tệp mã tối đa 400 dòng, hàm tối đa 40 dòng; lớp trừu tượng ở `contracts/`, cài đặt ở `impl/`; `core`, `scene`, `fx` thuần (không đọc ghi tệp); chỉ `project` nối bộ phận cụ thể; test bốn mức (unit, module, integration, regression), mỗi `VK-nn` có test; lỗi có `pointer` và `fix`; không thêm gói bên thứ ba khi owner chưa duyệt; ảnh vàng (golden) không đổi trừ khi có lý do ghi ở `GOLDEN.md`; tài liệu SPEC, SAD, USAGE, KEYS, Vocabulary đổi cùng commit; khóa cũ vẫn dựng ra cùng khung

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Gọi bằng tên | mọi FX có tên duy nhất | PRB-1 |
| CR-2 | Một hệ đơn vị | lint báo khi trộn | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Mọi FX-nn có tên; `"fx": "<tên>"` dựng giống `"fx": "FX-nn"` (CR-1, C3)
- [x] 2. Vị trí và cỡ viết được bằng một hệ đơn vị theo D-205; lint báo tệp trộn hai hệ (CR-2)
- [x] 3. `note` được nhận ở cảnh và lớp, không cảnh báo (CR-2)
- [x] 4. Ảnh vàng không đổi; danh mục khóa (VK-98) và `KEYS.md` khớp; tài liệu cập nhật (CR-2)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-205 §3.2: bảng tên khai báo ở `project/models/fx_names.py`, đọc tên ở `scene_file_reader` (một chỗ chuẩn hóa về mã), `pack.defaults.fx`, trường `KeySpec.unit`
- **Rationale:** Chốt ở A, rà ở B; `comment` đã là khóa có sẵn nên chỉ cần kiểm chứng nó không đổi khung
- **Decision / authority reference:** D-205

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `project/models/fx_names.py`, `impl/fx_names.py`, `scene_file_reader.py`, `scene_schema.py` | bảng tên, đọc tên ở lớp và `join`, schema nhận tên | `"fx": "micro-push"` dựng như `FX-01` |
| 2 | `intent_wiring.py` | `pack.defaults.fx.<tên hoặc mã>` | khóa lớp bỏ trống được điền |
| 3 | `.github/scripts/rename_fx_docs.py` | đổi `FX-nn` thành tên trong tài liệu (`--check`, `--write`) | `--check` không còn tệp cần đổi |
| 4 | SPEC, USAGE, Vocabulary, KEYS.md | cập nhật cùng commit | check_docs OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** dừng nếu ảnh vàng đổi

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/` | mã, giản đồ, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 tools/vidkit/run_tests.py` | OK | xem commit | Pass |
| 2 | `python3 -m unittest tests.module.project.test_fx_names_table tests.integration.project.test_vk149_names_integration` (chạy trong `tools/vidkit`) | giống (phần tên); phần đơn vị chưa | tên: Pass; `KeySpec.unit` có, lệnh chuyển và lint chưa làm | Partial |
| 3 | `python3 -m unittest tests.integration.project.test_vk149_names_integration` (chạy trong `tools/vidkit`) | không cảnh báo | test `comment` (VK-152) | Pass |
| 4 | `python3 .github/scripts/check_docs.py` | OK | xem commit | Pass |

- **Independent review:** Pending — EPIC-039I

## Resume (optional; while unfinished)
- **Kết quả đã xác minh (2026-12-03):** tên hiệu ứng (VK-149, 29 tên khớp cột Tên của danh mục, tên và mã dựng ra cùng cảnh ở lớp và `join`), `comment` không đổi khung (VK-152), `pack.defaults.fx` (VK-154), trường `KeySpec.unit` hiện ở `video-describe` và KEYS.md, 232 tệp `.md` đổi `FX-nn` thành tên bằng `.github/scripts/rename_fx_docs.py` (không đụng bản ghi quyết định, bằng chứng, nhật ký nguồn và kết quả, việc đã xong, danh mục `fx/` và SPEC; 16 dòng có khoảng `FX-nn đến FX-mm` để lại cho người).
- **Chưa xong, AC2:** một hệ đơn vị. Chặn ở thiết kế: owner chọn tỉ lệ khung hình (Q-051) nhưng `x`, `y` của khóa máy quay là tọa độ trên ảnh (tỉ lệ ảnh hoặc pixel ảnh, không phải khung), nên đổi sang tỉ lệ khung đổi nghĩa; thẻ và chữ đã dùng tỉ lệ khung. Cần Planner chốt: (a) khóa trên ảnh dùng tỉ lệ ảnh (không đổi nghĩa; chỉ bỏ nhận pixel khi giá trị > 1, lệnh chuyển cần cỡ ảnh) hay (b) khác. Rồi viết lint báo pixel và lệnh chuyển có `--check` giữ băm khung bằng nhau.
- **Guard:** chưa bắt `FX-nn` mới viết vào tài liệu (sẽ làm các phiên đang chạy ở niche khác hỏng); nếu owner muốn, thêm `rename_fx_docs.py --check` vào `check_docs.py`.
- **Độc lập rà:** chưa (EPIC-039I).


- **Owner duyệt (chat 2026-12-03):** tọa độ camera dùng tỉ lệ ảnh gốc; chữ và thẻ dùng tỉ lệ khung. Cần công cụ chuyển pixel cũ có kiểm tra khung trước/sau, giữ video cũ dựng như trước. Chưa triển khai lint hoặc chuyển đổi.

- **Tiến độ 2026-12-03:** camera hỗ trợ `units: ratio` (x/w theo bề rộng, y theo chiều cao ảnh sau crop); không ghi đơn vị giữ pixel cũ. Đã có test so pixel và tỉ lệ trên cảnh mẫu. Chưa có lệnh chuyển và lint hỗn hợp; AC2 vẫn mở.

- **Tiến độ 2026-12-03 (lệnh chuyển và lint):** lệnh `video-scenes-units <dự án> [--write] [--check]` đổi camera pixel thành tỉ lệ ảnh sau `picture_tones.crop`, chỉ đổi khi tính ngược ra đúng pixel (sai số dưới 1e-6 px; ca thử: 0), giữ pixel và nêu lý do với ảnh thiếu, `ease: curve`, khóa không phải số. Tệp trộn pixel và tỉ lệ được cảnh báo khi đọc. Test `tests/module/project/test_camera_units_convert.py` (5) cùng `test_camera_units.py` qua. **Chưa làm:** chạy lệnh trên video thật và so khung trước/sau bằng `video-frame --compare` (không sửa tệp sản xuất khi chưa so); `curve` và `move` có tên với tỉ lệ vẫn bị từ chối; chỉ xử lý `cameras` của cảnh, chưa xử lý `picture.keys` trong `shots`. AC2 vẫn mở đến khi có so khung thật. Hành động kế tiếp: chạy `video-scenes-units` (báo cáo) trên VP-025_vi, sao chép sang thư mục tạm, `--write`, so từng giây.
- **So khung thật (2026-12-03, cùng phiên):** bản sao tạm của VP-025_vi, `video-scenes-units --write` đổi 7 camera, giữ 0; `video-frame --from 0 --to 66 --every 3 --compare <tệp cảnh cũ>`: 22 khung, độ lệch trung bình 0, tỉ lệ điểm ảnh đổi 0. Tệp sản xuất chưa sửa. AC2 đạt cho `cameras` của cảnh; giới hạn còn lại ghi ở trên. Còn lại: rà độc lập (EPIC-039I).
