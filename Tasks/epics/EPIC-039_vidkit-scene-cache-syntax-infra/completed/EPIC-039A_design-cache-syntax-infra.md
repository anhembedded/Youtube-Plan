# EPIC-039A — Bản thiết kế D-205: dựng lại theo cảnh, cú pháp cảnh cho AI, và lớp nền

**Status:** ✅ Done (2026-12-03)
**Task type:** Design
**Reasoning demand:** High — ba phần đụng `project`, `render`, `intent`, giản đồ cảnh và mọi video đang làm; nhiều lựa chọn có đánh đổi
**Readiness:** Ready — đầu vào là mã và tài liệu hiện có; không cần owner trước khi viết; các chọn lựa cần owner ghi thành Q trong bản thiết kế
**Source:** Owner, chat 2026-12-03 ([SRC-547](../../../../Docs/README.md#7-source-register)): *"C. va cac de xuat ... tao epic cho tui di, them tinh nang thi ko ngai redesign cho phu hop nhe"*, rồi *"ko can viet pro-13, viet epic va task cho tat cac ddi"*.
**Risk:** 🔴 — thiết kế sai làm hỏng video đang làm hoặc làm dựng từng phần khác dựng toàn bộ
**Size:** L — ba phần, có đo
**Epic:** [EPIC-039](../README.md)
**Gate:** Implement (bộ công cụ)
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Bảng vấn đề và bảng lớp nền: [README §1a](../README.md#1a-vấn-đề-đã-thấy-soát-mã-2026-12-03).
Owner chọn C (2026-12-03): làm cả dựng lại theo cảnh lẫn sửa cú pháp cảnh, và mở việc nâng lớp nền; cho phép thiết kế lại khi thêm tính năng. Soát mã 2026-12-03: `video-build` vẽ lại cả video mỗi lần; `build-manifest.json` chỉ băm đầu vào của cả dự án; Remotion có bộ đệm theo nội dung (`ContentAddressedMotionCache`); 1734 chỗ ghi `"fx": "FX-nn"` trong `Docs/Niches`, 0 tệp video dùng `shots`; SC-4 của VP-025_vi trộn pixel (`x: 960`) và tỉ lệ (`y: 0.76`); mốc thời gian là giây cứng.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Sửa một cảnh buộc vẽ lại cả video | Không có đơn vị đệm nhỏ hơn cả dự án | Thời gian của owner (C3) |
| PRB-2 | Tệp cảnh khó cho AI viết đúng | Hiệu ứng gọi bằng số, hai hệ đơn vị, mặc định lặp ở từng lớp, tầng ý định không ai dùng | Lỗi dựng, thời gian sửa |
| PRB-3 | Đổi lời đọc làm lệch mọi mốc thời gian | Mốc ghi bằng giây, không gắn với câu hay từ | Mọi cảnh có chữ hoặc chuyển động theo lời |
| PRB-4 | Vài bộ lọc chậm (nhóm kèm adjust 53 ms, glow 73 ms, blur 119 ms) | Vẽ CPU một luồng, bộ lọc chạy trên cả tờ cỡ khung | Thời gian dựng |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/SAD.md` | §4 Khối xây dựng, §5 Giao diện, §6 Chạy | Authoritative | main 2026-12-03 |
| `tools/vidkit/docs/SPEC.md` | bảng `VK-nn`, dòng VK-91, VK-98, VK-99, VK-113 | Authoritative | main 2026-12-03 |
| `tools/vidkit/vidkit/project/impl/json_build_manifest.py` | `JsonBuildManifest` | Reference | main 2026-12-03 |
| `tools/vidkit/vidkit/media/impl/motion_cache.py` | `ContentAddressedMotionCache` | Reference | main 2026-12-03 |
| `tools/vidkit/vidkit/render/impl/parallel_scene_renderer.py` | `ParallelSceneRenderer` | Reference | main 2026-12-03 |
| `tools/vidkit/docs/modules/intent.md` | cả tệp (`shots`, `pack`, `registry`) | Authoritative | main 2026-12-03 |
| .agents/rules/vidkit-code-rules.md | §1 đến §10 | Authoritative | main 2026-12-03 |
| `Docs/Decisions/D-200_vidkit-epic-036-design-recheck.md` | §2 số đo, §7 | Reference | 2026-12-02 |

### 1.4 Scope
- **In-scope:** một bản ghi quyết định mới (PRB, CR, SL, OPT, thiết kế chọn, kế hoạch chuyển đổi, các Q cho owner); dòng `VK-nn` mới ở SPEC ở trạng thái `S` hoặc `B`; đo thời gian dựng toàn bộ của một video thật làm mốc
- **Out-of-scope:** viết mã (D đến H); đo lớp nền (C)
- **Invariants to preserve:** tệp mã tối đa 400 dòng, hàm tối đa 40 dòng; lớp trừu tượng ở `contracts/`, cài đặt ở `impl/`; `core`, `scene`, `fx` thuần (không đọc ghi tệp); chỉ `project` nối bộ phận cụ thể; test bốn mức (unit, module, integration, regression), mỗi `VK-nn` có test; lỗi có `pointer` và `fix`; không thêm gói bên thứ ba khi owner chưa duyệt; ảnh vàng (golden) không đổi trừ khi có lý do ghi ở `GOLDEN.md`; tài liệu SPEC, SAD, USAGE, KEYS, Vocabulary đổi cùng commit; video cũ vẫn dựng được trong lúc chuyển; dựng từng phần phải ra cùng tệp như dựng toàn bộ

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Dựng lại khi sửa 1 trong 5 cảnh | Ước tính và cách đo; ví dụ dưới 30% thời gian dựng toàn bộ | PRB-1 |
| CR-2 | Dựng từng phần bằng dựng toàn bộ | Có cách kiểm bằng máy (so khung hoặc băm khung) | PRB-1 |
| CR-3 | AI viết cảnh ít lỗi | Số khóa mỗi cảnh, một hệ đơn vị, gọi hiệu ứng bằng tên | PRB-2 |
| CR-4 | Đổi lời đọc không lệch mốc | Mốc gắn câu hoặc từ; cảnh không đổi lời không phải dựng lại | PRB-3 |
| CR-5 | Chuyển video cũ không đổi hình | Lệnh chuyển; so khung trước và sau | PRB-2 |

## 3. Acceptance criteria
- [x] 1. `D-205` có PRB, CR, SL (ít nhất 2 cách cho mỗi phần), OPT và thiết kế chọn cho: đệm theo cảnh (dấu vân tay, định dạng đoạn, chuyển cảnh vắt qua ranh giới, phụ đề, âm thanh), cú pháp (tên hiệu ứng, một hệ đơn vị, `note`, mặc định ở gói, mốc theo lời, `shots` mặc định), và cách chuyển video cũ (CR-1, C3)
- [x] 2. Có số đo dựng toàn bộ của VP-025_vi (giây, máy phiên) và hồ sơ thời gian theo bước (vẽ, bộ lọc, mã hóa, trộn tiếng) làm mốc cho CR-1 và cho C (CR-2)
- [x] 3. Các chọn lựa cần owner duyệt ghi thành câu hỏi `Q-nnn` trong `Docs/README.md` §5, ít nhất: hệ đơn vị chọn; chuyển các video owner đã duyệt sang cách viết mới; tên hiệu ứng có đổi chữ trong tài liệu kênh không (CR-3)
- [x] 4. Thứ tự và phạm vi của D, E, F, G chốt, để Planner điền DoR của chúng (CR-4)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Viết bản thiết kế theo quy tắc tách vấn đề, tiêu chí và giải pháp (PRB → CR → SL → OPT)
- **Rationale:** Owner cho phép thiết kế lại; ba phần dùng chung giản đồ cảnh nên thiết kế chung một bản
- **Decision / authority reference:** [SRC-547](../../../../Docs/README.md#7-source-register); [D-200](../../../../Docs/Decisions/D-200_vidkit-epic-036-design-recheck.md)

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit` (VP-025_vi) | chạy `video-build --quality final` hai lần, ghi giây; chạy lại với `python3 -m cProfile` để có thời gian theo bước | có mốc và hồ sơ thời gian |
| 2 | `Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md` | điền §1 đến §3 (đã giữ số, trạng thái Proposed) | bản ghi đủ |
| 3 | `tools/vidkit/docs/SPEC.md` | thêm dòng `VK-nn` mới ở trạng thái `S` (chưa làm, được miễn kiểm truy vết); task D đến G đổi sang `B` cùng test của chúng; không thêm vào `PENDING` (cần owner) | SPEC khớp D-205 |
| 4 | `Docs/README.md` §4, §5 | dòng bản thiết kế và các Q | sổ cập nhật |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu đo VP-025_vi lỗi vì thiếu tệp, đo một video khác trong `Docs/Niches/**/produce/` và ghi tên
- **Stop conditions:** dừng nếu thiết kế cần đổi một quyết định đã duyệt (D-196, D-199, D-200) mà owner chưa đồng ý

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md` | bản thiết kế |
| `tools/vidkit/docs/SPEC.md` | yêu cầu mới |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | đọc bản thiết kế theo AC1 | đủ ba phần, mỗi phần có SL và OPT | [D-205](../../../../Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md) §2.3 (SL-01 đến SL-12), §2.4 (OPT-A, B, C), §3 | Pass |
| 2 | đọc bản thiết kế §số đo | có giây và máy đo | D-205 §1: 168,3 s và 162,1 s, máy phiên cloud 4 lõi; hồ sơ theo lớp và hàm ở [S1](../../../../Docs/Project-Management/Initiation-phase/De-risk/EPIC-039_vidkit-infra/S1_infrastructure-spike.md) §S1-1 | Pass |
| 3 | `python3 .github/scripts/check_docs.py` | OK | Q-051 đến Q-054 ở `Docs/README.md` §5; guard chạy ở bước đóng | Pass |
| 4 | đọc README của epic | DoR của D–G điền được | D-205 §3.3 chốt thứ tự D, E, F, G, H; DoR của D–G còn `Draft`, Planner điền sau EPIC-039B | Partial: thứ tự và phạm vi chốt, DoR chưa điền (đúng quy trình: sau khi rà) |

- **Independent review:** Pending — [EPIC-039B](../incomplete/EPIC-039B_review-design.md) rà trong ngữ cảnh mới; EPIC-039A chưa được dùng để mở D đến G cho tới khi B qua

## Notes
- Mốc cho CR-1 và C ở D-205 §1. Phát hiện làm đổi thiết kế: lớp nền ít đổi hơn dự kiến (S1): chỗ chậm nhất là `Affine.warp` của Pillow, không phải chữ hay gradient; Skia không có lợi ở chỗ nóng.
- Mục tiêu "sửa 1 trong 5 cảnh dưới 30% lần dựng" ở README của epic **không đạt** với OPT-A (ước khoảng 41 đến 50%) vì mã hóa 52 s vẫn chạy lại; chỉ đạt được với đệm đoạn đã mã hóa (SL-02, OPT-B, không giống từng byte bản một mạch). D-205 §2.4 ghi đánh đổi; owner có thể chọn OPT-B khi xem. Số trên là ước tính, đo thật ở EPIC-039D và I.
- Khoảng trống: cỡ tệp đệm ffv1 chưa đo (EPIC-039D đo); DoR của D đến G điền sau EPIC-039B.

