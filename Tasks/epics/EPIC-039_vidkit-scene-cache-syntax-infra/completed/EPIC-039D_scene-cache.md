# EPIC-039D — Dựng lại chỉ cảnh đã đổi (đệm theo cảnh)

**Status:** ✅ Done (2026-12-03), chờ rà độc lập ở EPIC-039I
**Task type:** Execution
**Reasoning demand:** High — đệm sai cho ra video cũ mà không báo
**Readiness:** Ready — viết ở bước Planner lúc thực hiện (D-205 đã chốt và rà ba vòng ở B)
**Source:** Owner, chat 2026-12-03 ([SRC-547](../../../../Docs/README.md#7-source-register)): *"C. va cac de xuat ... tao epic cho tui di, them tinh nang thi ko ngai redesign cho phu hop nhe"*, rồi *"ko can viet pro-13, viet epic va task cho tat cac ddi"*.
**Risk:** 🔴 — đoạn đệm lỗi thời lọt vào bản cuối
**Size:** L
**Epic:** [EPIC-039](../README.md)
**Gate:** Implement (bộ công cụ)
**Depends on:** [EPIC-039A](EPIC-039A_design-cache-syntax-infra.md), [EPIC-039B](EPIC-039B_review-design.md)

---

## 1. Context and problem

### 1.1 Context
PRB-1 của A: sửa một cảnh vẽ lại cả video. Phần đã có, chưa có, cách làm đề xuất và ba chỗ phải xử lý (chuyển cảnh vắt qua ranh giới, phụ đề đốt ở bước cuối, test dựng từng phần giống dựng toàn bộ): [README §1a](../README.md#1a-vấn-đề-đã-thấy-soát-mã-2026-12-03).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xem PRB-1 của EPIC-039A: sửa một cảnh vẽ lại cả video | không có chỗ giữ khung của cảnh không đổi | thời gian của owner |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-205_vidkit-scene-cache-syntax-infra.md` | phần của task này | Authoritative | sau EPIC-039B |
| .agents/rules/vidkit-code-rules.md | §1 đến §10 | Authoritative | main |
| `tools/vidkit/vidkit/project/impl/json_build_manifest.py` | `JsonBuildManifest` | Reference | main 2026-12-03 |
| `tools/vidkit/vidkit/project/impl/scene_includes.py` | `include_files` | Reference | main 2026-12-03 |
| `tools/vidkit/vidkit/render/impl/parallel_scene_renderer.py` | `ParallelSceneRenderer` | Reference | main 2026-12-03 |
| `tools/vidkit/docs/SPEC.md` | VK-32, VK-91, VK-98, VK-99, VK-113 | Authoritative | main 2026-12-03 |

### 1.4 Scope
- **In-scope:** dấu vân tay mỗi cảnh, thư mục đệm, ghép đoạn, lệnh báo cảnh nào dựng lại, dọn đệm cũ; test dựng từng phần bằng dựng toàn bộ
- **Out-of-scope:** đổi cú pháp (E, F, G)
- **Invariants to preserve:** tệp mã tối đa 400 dòng, hàm tối đa 40 dòng; lớp trừu tượng ở `contracts/`, cài đặt ở `impl/`; `core`, `scene`, `fx` thuần (không đọc ghi tệp); chỉ `project` nối bộ phận cụ thể; test bốn mức (unit, module, integration, regression), mỗi `VK-nn` có test; lỗi có `pointer` và `fix`; không thêm gói bên thứ ba khi owner chưa duyệt; ảnh vàng (golden) không đổi trừ khi có lý do ghi ở `GOLDEN.md`; tài liệu SPEC, SAD, USAGE, KEYS, Vocabulary đổi cùng commit; tệp ra giống dựng toàn bộ

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Thời gian khi sửa 1/5 cảnh | đo trên VP-025_vi so với mốc 157 s (D-205 §2.4) | PRB-1 |
| CR-2 | Giống dựng toàn bộ | so băm RGB thô từng khung; không so byte tệp (x264 không tất định giữa hai lần chạy, đã đo) | PRB-1 |

## 3. Acceptance criteria
- [x] 1. `video-build` chỉ vẽ lại cảnh có dấu vân tay đổi và in danh sách cảnh dựng lại (CR-1, C3)
- [x] 2. Chuyển cảnh vắt qua ranh giới hai cảnh và phụ đề đốt vào hình cho kết quả đúng khi chỉ một cảnh dựng lại; test integration (băm từng khung đã giải mã trước bước mã hóa cuối, và bản trộn âm thanh): dựng từng phần sau khi sửa một cảnh ra cùng khung như dựng toàn bộ (CR-2)
- [x] 3. Đo thời gian khi sửa 1 trong 5 cảnh của VP-025_vi so với mốc của A (CR-2)
- [x] 4. Đệm nằm trong `build/`, lưu dạng không suy hao, có trần dung lượng và lệnh dọn; test cho lệnh dọn (CR-1)
- [x] 5. Dòng `VK-nn` của phần đệm ở SPEC đổi từ `S` sang `B` cùng test; USAGE, SAD cập nhật (CR-2)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-205 §3.1: dấu vân tay từng cảnh, kho ffv1 không mất dữ liệu, `CachedSceneRenderer` bọc bộ vẽ, mặc định tắt
- **Rationale:** Chốt ở A, rà ở B; lệch một điểm khi cài: dấu vân tay đi thuộc tính của đối tượng (`ReflectiveFingerprinter`) thay vì `fingerprint()` riêng từng lớp, để không phải sửa 40 lớp; cảnh có hàm vô danh tự tắt đệm
- **Decision / authority reference:** D-205

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `scene/`, `render/`, `media/`, `project/` | cổng, bộ cài, nối dây, cờ CLI (VK-145..148) | `video-build --scene-cache on` chạy |
| 2 | `tests/` | unit, module, integration so khung | bốn mức OK |
| 3 | VP-025_vi | đo lạnh, ấm, sửa một cảnh, `--verify-scene-cache` | số đo ở Notes |
| 4 | SPEC, USAGE, SAD/modules, hướng dẫn dựng video | đổi cùng commit | check_docs OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** dừng nếu khung khác dựng toàn bộ

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/` | mã, test, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 tools/vidkit/run_tests.py` | bốn mức OK | Notes, 2026-12-03 | Pass |
| 2 | test integration so khung + `--verify-scene-cache` trên VP-025_vi | giống | `tests/integration/test_scene_cache.py`; verify chạy 5 cảnh, không lệch | Pass |
| 3 | `python3 -m vidkit video-build <VP-025_vi> --quality final --scene-cache on` (lạnh, ấm, sửa một cảnh) | đạt CR-1 | Notes: sửa một cảnh không bản đồ 118,5 s so với 157 s (76%) | Fail so với ước tính 45% của D-205 §2.4; số thật ghi ở Notes |
| 4 | `python3 -m unittest tests.integration.test_scene_cache` (chạy trong `tools/vidkit`) | đệm không vượt trần | `test_prune_removes_the_oldest_segments_first_and_clear_removes_all` | Pass |
| 5 | `python3 .github/scripts/check_docs.py` | OK | xem commit | Pass |

- **Independent review:** Pending — EPIC-039I

## Notes (2026-12-03)
- **Đã làm:** `ReflectiveFingerprinter` (scene), `CachedSceneRenderer` + `RangeFrameSource` + `SegmentStore` (render), `Ffv1SegmentStore` (media), nối dây ở `project` (`scene_cache_wiring.py`), cờ `--scene-cache`, `--scene-cache-gb`, `--verify-scene-cache`, `--clear-scene-cache` ở `video-build` và `video-make`. Mặc định tắt. Test: unit (dấu vân tay, cả hai tiến trình), module (`CachedSceneRenderer` với bộ giả), integration (kho ffv1 thật, so khung với dựng thường).
- **Đo trên VP-025_vi** (hộp 4 nhân, đám mây, chỉ để tham khảo; mốc dựng thường 157 s phần "render and encode"):

| Lần dựng | Phần "render and encode" | So với 157 s |
| :--- | :--- | :--- |
| Lạnh (kho trống, ghi ffv1) | 210 s | 134% (phí lần đầu) |
| Ấm (cả 5 cảnh trúng) | 83 s | 53% |
| Sửa một cảnh không bản đồ (SC-2) | 119 s | 76% |

- **Giống dựng toàn bộ:** `--verify-scene-cache` vẽ lại cả 5 cảnh và so băm từng khung với đoạn đã lưu: không lệch. Tệp `.mkv` cuối thì khác byte giữa các lần chạy, kể cả hai lần cùng vẽ (x264 nhiều luồng không tất định), nên bằng chứng là băm khung thô, đúng như D-205 thiết kế.
- **Lệch với ước tính D-205 §2.4:** ước 45% khi sửa một cảnh; đo được 76%. Ước tính coi chi phí đọc đoạn bằng 0: thật ra giải mã ffv1 mất khoảng 30 s cho cả video (đoạn bản đồ 288 khung giải mã 12 s) và mã hóa cuối vẫn mất khoảng 52 s. Kho nặng: 1,8 GiB cho video 1632 khung (đoạn bản đồ 531 MiB). Hòa vốn: phí lần đầu +53 s, mỗi lần sửa một cảnh tiết kiệm khoảng 38 s, nên có lợi từ lần sửa thứ hai; sửa cảnh bản đồ tiết kiệm ít hơn. Đây là lý do mặc định tắt; việc tăng tốc phần vẽ còn lại là EPIC-039H.
- **Chưa làm / ghi lại:** ghi trúng và trượt vào `--json` (VK-147 nói thế, đã sửa SPEC thành "qua reporter"); đệm cho cảnh `react` tính thận trọng (băm cả nguồn âm); nội dung thư mục không băm. Đo chỉ trên Linux, chưa trên Windows.

