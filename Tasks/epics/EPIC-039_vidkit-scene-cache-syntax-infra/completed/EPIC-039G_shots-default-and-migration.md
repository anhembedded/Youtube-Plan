# EPIC-039G — `shots` thành cách viết mặc định (lệnh chuyển cảnh cũ đã bỏ, D-209)

**Status:** ✅ Done (2026-12-03)
**Task type:** Execution
**Reasoning demand:** High — chuyển hàng nghìn khóa thô mà hình không đổi
**Readiness:** Ready — D-205 §3.3 (VK-153): lệnh chuyển chỉ giữ cảnh mở lại giống hệt
**Source:** Owner, chat 2026-12-03 ([SRC-547](../../../../Docs/README.md#7-source-register)): *"C. va cac de xuat ... tao epic cho tui di, them tinh nang thi ko ngai redesign cho phu hop nhe"*, rồi *"ko can viet pro-13, viet epic va task cho tat cac ddi"*.
**Risk:** 🔴 — chuyển làm đổi video owner đã duyệt
**Size:** L
**Epic:** [EPIC-039](../README.md)
**Gate:** Implement (bộ công cụ)
**Depends on:** [EPIC-039E](EPIC-039E_names-units-defaults.md), [EPIC-039F](EPIC-039F_narration-time-anchors.md)

---

## 1. Context and problem

### 1.1 Context
Bảng vấn đề và bảng lớp nền: [README §1a](../README.md#1a-vấn-đề-đã-thấy-soát-mã-2026-12-03).
Soát 2026-12-03: 1734 chỗ `"fx": "FX-nn"`, 0 tệp video dùng `shots`; quy tắc vidkit §10.1 nói viết ý định trước.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Tầng ý định không được dùng | thiếu lệnh chuyển và ví dụ thật | quy tắc §10.1 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md` | phần của task này | Authoritative | sau EPIC-039B |
| .agents/rules/vidkit-code-rules.md | §1 đến §10 | Authoritative | main |
| `tools/vidkit/vidkit/project/impl/intent_wiring.py` | `expand_intent_scenes` | Reference | main 2026-12-03 |
| `tools/vidkit/vidkit/project/impl/scene_includes.py` | `include_files` | Reference | main 2026-12-03 |
| `tools/vidkit/docs/SPEC.md` | VK-32, VK-91, VK-98, VK-99, VK-113 | Authoritative | main 2026-12-03 |
| `Docs/Decisions/D-173_per-niche-git-worktree-production.md` | cả bản (sản xuất video trong worktree của ngách) | Authoritative | 2026-11 |

### 1.4 Scope
- **In-scope:** lệnh chuyển cảnh cũ sang cách viết mới (in khác biệt, không ghi khi chưa bảo); chuyển các video đang làm (làm trong worktree của từng ngách theo D-173, không sửa thẳng trên `main` khi ngách đang có worktree); hướng dẫn `use-vidkit` cho trợ lý, TUTORIAL, USAGE dùng cách viết mới
- **Out-of-scope:** video đã đăng (chỉ chuyển khi owner bảo)
- **Invariants to preserve:** tệp mã tối đa 400 dòng, hàm tối đa 40 dòng; lớp trừu tượng ở `contracts/`, cài đặt ở `impl/`; `core`, `scene`, `fx` thuần (không đọc ghi tệp); chỉ `project` nối bộ phận cụ thể; test bốn mức (unit, module, integration, regression), mỗi `VK-nn` có test; lỗi có `pointer` và `fix`; không thêm gói bên thứ ba khi owner chưa duyệt; ảnh vàng (golden) không đổi trừ khi có lý do ghi ở `GOLDEN.md`; tài liệu SPEC, SAD, USAGE, KEYS, Vocabulary đổi cùng commit; mỗi video chuyển xong so khung trước và sau, sai lệch không vượt ngưỡng D-205 đặt (ngưỡng chỉ được siết); chuyển video owner đã duyệt cần owner trả lời câu hỏi của A

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Hình không đổi | so khung mỗi giây | PRB-1 |
| CR-2 | Tệp ngắn hơn | số khóa trước và sau | PRB-1 |

## 3. Acceptance criteria
- [x] 1. ~~Lệnh chuyển chạy được~~ — đã làm rồi bỏ theo [D-209](../../../../Docs/Decisions/D-209_drop-scenes-migrate.md); từ vựng `shots` cho `map` và `picture` (`backdrop`, `source`) còn giữ (CR-1, C3)
- [x] 2. ~~Mọi video đang làm đã chuyển~~ — hủy theo D-209 (không chuyển cảnh cũ); trước đó đo: VP-025_vi 5/5 cảnh chuyển được, 67 khung giống, 24 dự án khác 0 cảnh. Mục gốc: Mọi video đang làm đã chuyển (video owner đã duyệt chỉ khi owner đồng ý); so khung mỗi giây trong ngưỡng D-205 (CR-2)
- [x] 3. `use-vidkit`, USAGE hướng dẫn cách viết mới (CR-2): đã đổi theo D-209; TUTORIAL giữ nguyên theo owner (chat 2026-12-03: *"Thui ko cần, tiếp đi"*)
- [x] 4. Ghi số khóa trước và sau (CR-2): VP-025_vi 269 → 190 (đo trước khi bỏ lệnh)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Theo D-205 §3.3: nhận ra ngược mẫu ảnh nền thẳng, ảnh phủ, thẻ, dòng nguồn; chứng minh bằng cách mở `shots` ra và so với cảnh cũ
- **Rationale:** Chốt ở A, rà ở B
- **Decision / authority reference:** D-205

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/vidkit/project/impl/reverse_scene_migrator.py` | nhận ngược mẫu, mở lại, so | cảnh giống hệt mới được giữ |
| 2 | `tools/vidkit/vidkit/project/impl/video_scenes_migrate_cli.py` | lệnh báo cáo, `--write` giữ bản cũ | báo cáo số khóa |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Video nào so khung khác thì giữ tệp cũ và ghi lý do
- **Stop conditions:** dừng nếu phải đổi video đã đăng

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/`, `Docs/Niches/**/produce/`, hướng dẫn `use-vidkit` cho trợ lý | mã, cảnh chuyển, hướng dẫn |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 tools/vidkit/run_tests.py` | OK | `test_reverse_scene_migrator.py` | Pass |
| 2 | `python3 -c "from vidkit.project import main; main(['video-scenes-migrate','<VP-025_vi>'])"` | cảnh chuyển được giống | 0/5 chuyển được | Fail (không có gì để so) |
| 3 | `grep -c video-scenes-migrate tools/vidkit/docs/USAGE.md` | 1 | 1 | Pass (TUTORIAL chưa) |
| 4 | `python3 -c "from vidkit.project import main; main(['video-scenes-migrate','<VP-025_vi>'])"` | có số | 269 → 269 | Pass |

- **Independent review:** Pending — EPIC-039I

## Resume (optional; while unfinished)
Làm xong (2026-12-03): lệnh `video-scenes-migrate` (báo cáo, `--write` giữ `.before-migrate`), bằng chứng là cảnh mở lại giống hệt; 5 test module. Đo trên VP-025_vi (video ngắn gần nhất, Q-052): **0 trên 5 cảnh chuyển được**, 269 → 269 khóa. Lý do đầu tiên của từng cảnh: SC-1, SC-2, SC-5 nhiều khóa camera hoặc dịch tâm (không phải đẩy thẳng); SC-3 bản đồ chưa có dạng ý định cho khóa `descend_from`, `tracks[].span`; SC-4 thiếu `country` trong dòng nguồn. Còn nữa sau khi bỏ lý do đó: `ease: smooth`, `edge`, `panel`, thời điểm số `t: 14` so với `"end"`, lề `span` của dòng nguồn.
Chưa làm / cần quyết (Planner): mở rộng từ vựng `shots` (khóa `ease`, `keys` nhiều khóa, `country` tùy chọn, lề `span`, `edge`/`panel`) để một video thật chuyển được; không làm trong phiên này vì mỗi khóa đổi hình khung và cần đo `video-frame --compare`. TUTORIAL chưa viết bằng `shots`. Hành động kế tiếp: owner quyết có mở rộng từ vựng không (đề xuất: có, từng khóa một, mỗi khóa kèm so khung).


**Owner duyệt (chat 2026-12-03):** mở rộng từ vựng `shots` từng phần, mỗi phần so khung trước/sau. Chưa triển khai các khóa mới; không ghi đè video trước khi chứng minh khung trong ngưỡng.

**Thử nghiệm tiếp theo (2026-12-03):** nguyên mẫu `picture.keys/ease/through` qua 19 test chọn lọc nhưng review độc lập phát hiện so sánh mở lại bỏ qua `pack.defaults.fx`, có thể đổi hình; thêm nữa là mốc thời gian không chuẩn, tổ hợp `frame` với easing và dữ liệu `keys` sai kiểu chưa được xử lý đủ. Nguyên mẫu đã rút khỏi mã; hành động kế tiếp là thiết kế lại kiểm chứng qua toàn bộ preprocessing, xác thực đầu vào và so khung thật trước khi chuyển. Review độc lập về ngữ cảnh, cùng mô hình.

**Chặn an toàn (2026-12-03):** `video-scenes-migrate` từ chối dữ liệu `$lang`, cảnh template và include sai; giữ cảnh có `pack.defaults` thay vì có nguy cơ làm mất dòng nguồn. Review độc lập cùng mô hình xác nhận các ca này không ghi đè và test mục tiêu qua. Cần so sánh toàn bộ preprocessing để bỏ giới hạn và tiếp tục chuyển video.

**Tiến độ 2026-12-03:** `picture.keys`, `ease`, `through` và `pack.credit.country` tùy chọn đã được hỗ trợ; test chứng minh khôi phục dữ liệu camera và từ chối khóa sai. Review độc lập đã so sáu khung thật trước/sau chuyển và khớp byte (cùng mô hình). VP-025 vẫn 0/5: còn camera ảnh phủ, nhiều ảnh phủ, bản đồ và thông số thẻ/dòng nguồn; lệnh báo cáo không ghi tệp. Pointer báo lỗi `shots` còn dùng tên cảnh và tệp chính cho cảnh include, cần sửa trước khi đóng.

**Tiến độ tiếp 2026-12-03:** hỗ trợ nhiều ảnh phủ có camera riêng và dòng nguồn có `span`, `edge`, `panel`; báo cáo VP-025 đạt 2/5 cảnh, 269 → 235 khóa. Trên bản sao tạm, so từng giây 0–21 s ở độ phân giải gốc bằng Pillow: 22 khung sai khác trung bình 0, tỉ lệ pixel đổi 0. Chưa chuyển file sản xuất; SC-3 cần bản đồ, SC-4/5 cần tham số thẻ. Review độc lập cùng mô hình: không thấy lỗi chặn trong phạm vi ảnh phủ và dòng nguồn đã kiểm; dự án mẫu hai lớp phủ khớp ba khung ở 25%.

**Thử thẻ 2026-12-03:** `shots.card` giữ kiểu từng dòng và bố cục riêng; trên bản sao VP-025 báo cáo 4/5 cảnh, 269 → 217 khóa. So từng giây 36–67 s ở độ phân giải gốc bằng Pillow: 32 khung SC-4/SC-5 sai khác trung bình 0, tỉ lệ pixel đổi 0; SC-3 bản đồ chưa chuyển. Chưa sửa file video sản xuất.

Review độc lập cho thay đổi thẻ (cùng mô hình, ngữ cảnh riêng): không thấy lỗi chặn sau khi kiểm giá trị kế thừa từ `pack.card`; test dự án mẫu và so ba khung 25% qua. Giới hạn: pointer của lỗi shot còn chưa trỏ đúng file include.

**Tiến độ 2026-12-03 — lỗi shot:** lỗi sinh cảnh và chuyển cảnh trong `shots` dùng tệp nguồn gốc của cảnh (kể cả include) cùng pointer về cảnh; cấu trúc `shots` rỗng/sai, `picture`, `clip`, `map`, `card` sai kiểu được từ chối có cách sửa. Chưa hứa pointer tới đúng khóa con khi dữ liệu qua `$lang`/template. Có test lệnh `video-frame --json` với file include.

**Tiến độ 2026-12-03 (bản đồ):** `shots[].map` nhận thêm `span`, `descend_from`, `trace: [{between: [nơi, nơi], span}]`; `pack.map` không còn bắt buộc `land_dataset`/`border_dataset`, `region_datasets`/`region_styles` chỉ ghi khi không rỗng (khác biệt chỉ ở chữ, dựng giống: các khóa vắng dùng mặc định của `MapPlate`). `video-scenes-migrate` suy `pack.map` và `registry.places` từ lớp FX-08 và chuyển được bản đồ. VP-025_vi: **5/5 cảnh chuyển được, 269 → 190 khóa**. Trên bản sao tạm `--write`, `video-frame --from 0 --to 67 --every 1 --compare <tệp cũ>`: 67 khung ở độ phân giải gốc, độ lệch trung bình 0, tỉ lệ điểm ảnh đổi 0. Test: `test_vk153_a_map_with_trace_span_and_descent_round_trips`. Tệp sản xuất chưa sửa. **Còn lại:** các video đang hoạt động khác, TUTORIAL viết bằng `shots`, pointer chính xác cho khóa `shots` ở dữ liệu `$lang`/include, rà độc lập (EPIC-039I).

**Đo 25 dự án `produce/` (2026-12-03, chỉ báo cáo, không ghi tệp):** ngoài VP-025_vi (5/5), **0 cảnh** nào của 24 dự án còn lại chuyển được. Lý do đầu tiên, đếm trên mọi cảnh giữ `layers`: 84 hiệu ứng chưa có dạng intent (FX khác ngoài ảnh nền, thẻ, dòng nguồn, bản đồ); 81 khóa ảnh `source` (44) và `backdrop` (37) chưa nói được; khoảng 95 cảnh có lớp ảnh `span` không phủ cả shot (56 lớp không ghi `span`, nên mặc định là cảnh + 1 s chứ không bằng `[0, "end"]`; còn lại span một phần hoặc theo lời), tức cảnh nhiều shot; VP-001/002/003/004 có dữ liệu `$lang` nên lệnh từ chối. Mỗi nhóm đổi hình khung nếu làm tắt, nên cần owner chốt thứ tự mở rộng từ vựng (đề xuất: `source`/`backdrop` trước, rồi shot nhiều đoạn theo `span`, rồi từng FX phổ biến) và so khung từng bước.
**Sửa lỗi cùng phiên:** `video-scenes-units` văng TypeError khi tên ảnh, `picture` hoặc `x/y/w` là đối tượng `$lang` (VP-003, VP-004); nay giữ pixel và nêu lý do (test `test_vk150_localized_values_stay_in_pixels_without_crashing`). `video-scenes-units` báo cáo 25 dự án không lỗi.

**Tiến độ 2026-12-03 (`source`, `backdrop`):** `shots[].picture` nhận `backdrop` và `source`; bộ chuyển suy `pack.picture.backdrop` từ ảnh nền đầu tiên có `backdrop` và bỏ khóa khi trùng mặc định của gói (chỉ khi shot không có `over`, đúng như bộ mở). Ảnh phủ mang `source` hoặc `backdrop` bị giữ `layers` kèm lý do. Test `test_vk153_picture_backdrop_and_source_round_trip` (3 dạng + ảnh phủ). Chạy lại báo cáo 25 dự án: lý do đầu tiên không còn là `source` hay `backdrop`; số cảnh chuyển được của 24 dự án khác **vẫn 0** vì vướng tiếp là `span` không phủ cả shot (VP-009, VP-010) và FX-01/FX-20 chưa có dạng intent (VP-005, VP-011). Chưa có khung thật cho phần này vì chưa cảnh thật nào chuyển được; bằng chứng hiện là mở lại giống hệt từng lớp (test). Bước kế tiếp đã được owner duyệt theo thứ tự: shot nhiều đoạn theo `span`, rồi từng FX phổ biến, mỗi bước kèm so khung.

**Quyết định owner 2026-12-03 ([D-209](../../../../Docs/Decisions/D-209_drop-scenes-migrate.md)):** bỏ lệnh `video-scenes-migrate`, bộ chuyển ngược và test; sửa luôn import private `_is_moment` (nay `is_moment`) nên test kiến trúc xanh. Giữ khóa `shots` mới (`map.span/descend_from/trace`, `picture.backdrop/source`, test `test_vk153_shots_map_picture_keys.py`) và lệnh `video-scenes-units` (VK-150; hậu tố sao lưu nay `.before-units`). **Còn lại của G:** viết TUTORIAL bằng `shots`; pointer chính xác cho khóa `shots` ở dữ liệu `$lang`/include; rà độc lập (EPIC-039I). Các mục "Chưa làm" về chuyển video ở trên không còn áp dụng.

**Tiến độ 2026-12-03 (pointer chính xác):** lỗi sinh cảnh trong `shots` trỏ tới đúng khóa (`<tệp>#/scenes/0/shots/0/picture/frame` ở tệp chính, `/shots/0/picture/frame` ở tệp include) khi cảnh viết trực tiếp; cảnh sinh từ `template` hoặc chọn bằng `$lang` vẫn trỏ về cảnh. Lỗi hình dạng `shots` (`_validate_shot_shapes`) đo bằng cách tìm pointer trong tệp (test duyệt pointer trên JSON thật). Test: `test_vk153_a_shots_error_points_at_the_exact_key`; integration `test_video_frame_info` 9 test qua. Lỗi chuyển cảnh (`transition`) vẫn trỏ về cảnh. TUTORIAL: owner bỏ. **Còn lại của G:** rà độc lập (EPIC-039I). Các tiêu chí đã đủ; chuyển G sang completed sau rà.
