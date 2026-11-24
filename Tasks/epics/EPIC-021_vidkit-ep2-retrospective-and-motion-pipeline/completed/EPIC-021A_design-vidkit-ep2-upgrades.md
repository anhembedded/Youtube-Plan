# EPIC-021A — Thiết kế và khóa hợp đồng 4 nâng cấp `vidkit` sau hậu kiểm Tập 2

**Status:** ✅ Done (2026-11-24)
**Task type:** Design
**Reasoning demand:** High — Cần chốt hợp đồng giữa `project`, `media`, `fx` và `qa` tuân thủ kiến trúc SOLID/DI của `vidkit` mà không làm gãy tương thích ngược hay ảnh vàng hiện có.
**Readiness:** Ready — Đủ đầu vào, tiêu chí và phạm vi thiết kế để khởi chạy ngay không cần tìm kiếm thăm dò.
**Source:** Hậu kiểm Tập 2 (`VP-016_en`) ngày 2026-11-24 và yêu cầu tạo epic tối ưu cho AI từ Owner.
**Risk:** 🟡 — Thay đổi sai ranh giới mô-đun (`fx` gọi I/O hoặc phá chuẩn trừu tượng) sẽ làm lỗi kiểm định kiến trúc `test_dependencies.py` và ảnh vàng.
**Size:** M — Thiết kế 4 hạng mục (`VK-85..88`), cập nhật `SPEC.md`/`CONTRACTS.md`/`modules/`/`Vocabulary §4` và khóa hợp đồng `DoR-1..DoR-7` cho `EPIC-021B`, `EPIC-021C`.
**Epic:** [EPIC-021](../README.md)
**Gate:** De-risk
**Depends on:** [D-069](../../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md), [D-075](../../../../Docs/Decisions/D-075_vidkit-design-and-code-together.md).

---

## 1. Context and problem

### 1.1 Context
Trong quá trình dựng Tập 2 (`the-fence-around-the-village`, `VP-016_en`), 4 điểm nghẽn kỹ thuật lặp lại ở tầng `project` và `fx`: (1) đổi mức nhạc `below_db` hay thay track khiến `video-make` render lại toàn bộ 12.803 khung (~`663 s`); (2) `_one_music` reset bài nhạc về `0:00` mỗi lần qua scene mới; (3) `ImageLayer.draw` dùng `canvas.paste` đè kín khung nên ảnh PNG trong suốt không bay nổi lên clip `FX-17`; (4) `MapPlate` thiếu cấu hình viền nét đứt và linter chưa kiểm va chạm giữa nhãn bên trong bản đồ với hộp `FX-19`/`FX-20` ở góc trên.

### 1.2 Core problems (`PRB-1..PRB-4`)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Phải render lại toàn bộ video ~11 phút chỉ để nghe thử bản phối audio mới | `video-make` chưa có nhánh remix audio + `ffmpeg -c:v copy` remux vào `.mp4` sẵn có | Tốc độ dựng, `VK-32` |
| PRB-2 | Nhạc nền 4 phút bị reset tại ranh giới cảnh hoặc phải gán `until` bằng số giây thô | `ProjectAudioPlanner._one_music` bắt đầu đọc file mới ở mỗi scene khai `"music"` | `D-100`, `CH-11`, `project_audio_planner.py` |
| PRB-3 | Sơ đồ PNG nền trong suốt không đè trực tiếp lên clip `FX-17` được | `ImageLayer.draw` gọi `canvas.paste` trực tiếp lên khung chính thay vì alpha composite | `VK-05`, `PRO-007`, `image_layer.py` |
| PRB-4 | Viền biên giới `FX-08` hardcode độ dày/màu và nhãn bản đồ có thể lấn hộp `FX-19`/`FX-20` | Thiếu tham số viền và kiểm tra vùng giao `heading_rects`/`places_rects` với thẻ HUD trên | `D-108`, `map_plate.py` |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/SPEC.md` | `#3.2..#3.5b` (`#L47-L89`) | Authoritative | `v0.5` (tới `VK-84`) |
| `tools/vidkit/docs/CONTRACTS.md` | `#1..#4` (`#L18-L90`) | Authoritative | `v0.3` |
| `.agents/rules/vidkit-code-rules.md` | `#1..#9` (`#L5-L89`) | Authoritative | `D-069`, `D-072`, `D-076` |
| `tools/vidkit/vidkit/project/impl/video_make_cli.py` | `add_make_arguments`, `_review_and_record` (`#L40-L120`) | Reference | Hiện hành sau `EPIC-016` |
| `tools/vidkit/vidkit/project/impl/project_audio_planner.py` | `ProjectAudioPlanner._scene_music`, `_one_music` (`#L103-L130`) | Reference | Hiện hành sau `EPIC-016D` |
| `tools/vidkit/vidkit/fx/impl/image_layer.py` | `ImageLayer.draw` (`#L13-L64`) | Reference | Hiện hành (`canvas.paste`) |
| `tools/vidkit/vidkit/fx/impl/map_plate.py` | `MapPlate.__init__`, `bounds`, `_box_coords` (`#L47-L120`) | Reference | Bản đã có `draw_dashed_border` |
| `Docs/VOCABULARY/README.md` | `#4 Thuật ngữ bộ công cụ` (`#L59-L119`) | Authoritative | Đã có `VK-84` |

### 1.4 Scope
- **In-scope:** Đánh mã yêu cầu `VK-85..VK-88` trong `tools/vidkit/docs/SPEC.md`; cập nhật hợp đồng/sơ đồ Mermaid trong `CONTRACTS.md`, `tools/vidkit/docs/modules/project.md`, `tools/vidkit/docs/modules/fx.md`, `Docs/VOCABULARY/README.md` §4; ghi quyết định thiết kế mới vào `Docs/Decisions/`; và điền đầy đủ bảng `DoR-1..DoR-7` để chuyển `EPIC-021B` và `EPIC-021C` sang `Readiness: Ready`.
- **Out-of-scope:** Viết mã Python cài đặt trong `tools/vidkit/vidkit/` (thuộc `EPIC-021B`, `EPIC-021C`), hoặc thiết kế pipeline HTML5/GSAP/Playwright của `PRO-007` (thuộc `EPIC-021E` sau duyệt).
- **Invariants to preserve:** `core`, `scene` và `fx` thuần túy không I/O; file ≤ 400 dòng và hàm ≤ 40 dòng; hành vi mặc định khi không bật cờ/thuộc tính mới giữ nguyên 0 điểm ảnh khác biệt trên ảnh vàng hiện có; mọi lớp có hành vi kế thừa lớp trừu tượng ở `contracts/`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ đặc tả & hợp đồng 4 hạng mục (`VK-85..VK-88`) không vi phạm chiều phụ thuộc | 4 mã `VK-85..88` xuất hiện đủ trong `SPEC.md`, `modules/*.md` và `Vocabulary §4`; sơ đồ Mermaid hợp lệ | PRB-1..PRB-4 |
| CR-2 | Sẵn sàng thực thi không thăm dò cho B và C (`DoR-1..DoR-7`) | `EPIC-021B` và `EPIC-021C` đạt 100% tiêu chuẩn cấu trúc `check_docs.py` khi đổi sang `Readiness: Ready` | PRB-1..PRB-4 |

## 3. Acceptance criteria
- [x] 1. Bổ sung 4 mã `VK-85` (`--audio-only` remix/remux), `VK-86` (`ProjectAudioPlanner` cross-scene / scene-anchored `until`), `VK-87` (`ImageLayer` `RGBA` alpha composite over `FX-17`), và `VK-88` (`MapPlate` border params + HUD clearance lint) vào `SPEC.md` và `Docs/VOCABULARY/README.md` §4 (R-14, D-069, D-075).
- [x] 2. Cập nhật thiết kế & sơ đồ trong `tools/vidkit/docs/modules/project.md`, `modules/fx.md`, `modules/qa.md` và `CONTRACTS.md` (chỉ rõ cổng trừu tượng, lớp cài đặt, test plan 4 tầng và khả năng tương thích ngược) (D-072, D-075).
- [x] 3. Ghi quyết định thiết kế mới tại `Docs/Decisions/` và điền trọn vẹn bảng `DoR-1..DoR-7` (dòng mã, ký hiệu, lệnh test cụ thể) cho `EPIC-021B` và `EPIC-021C`, nâng `Readiness` của cả hai lên `Ready` (D-069, O4).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Mở rộng trên kiến trúc DI hiện hữu của `vidkit`: (a) `MakeCommand` tách đường `--audio-only` tái dùng file `.mp4` sẵn có qua cổng remux trong `media`; (b) `SceneMusicSpec` hỗ trợ `"until": {"scene": "SC-n", "at": ...}` hoặc `"continue": true` ở `project_audio_planner.py`; (c) `ImageLayer` nhận tham số `transparent: bool = False` (hoặc nhận diện kênh alpha khi layer không phải bottom layer) để gọi `canvas.composite` thay vì `canvas.paste`; (d) `MapPlate` nhận cấu hình viền (`border_colour`, `border_width`) từ `Theme`/options và mở rộng `TextOverlapRule` kiểm va chạm nhãn trong bản đồ với HUD trên.
- **Rationale:** Giải quyết dứt điểm 4 điểm nghẽn Tập 2 mà không phải thêm gói bên thứ ba, giữ trọn ranh giới thuần túy của `fx` và không ảnh hưởng ảnh vàng mặc định.
- **Decision / authority reference:** Quy tắc kiến trúc [D-069](../../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md), [D-075](../../../../Docs/Decisions/D-075_vidkit-design-and-code-together.md), [D-076](../../../../Docs/Decisions/D-076_vidkit-no-hard-assumptions.md) và hậu kiểm `VP-016_en`.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/docs/SPEC.md` (`#3.2`, `#3.5b`) & `Docs/VOCABULARY/README.md` (`#4`) | Thêm `VK-85..VK-88` với nguồn, cách kiểm và thuật ngữ mới | Đặc tả và Từ điển thống nhất mã và tên |
| 2 | `tools/vidkit/docs/CONTRACTS.md`, `modules/project.md`, `modules/fx.md`, `modules/qa.md` | Cập nhật chữ ký cổng, sơ đồ lớp/luồng và kế hoạch test 4 tầng | Thiết kế mô-đun khớp quy tắc DI & D-072 |
| 3 | `Docs/Decisions/` (số tiếp theo sau `D-153`) & `Docs/README.md` §4 | Ghi quyết định thiết kế đã chốt và cập nhật sổ quyết định | Quyết định được khóa minh bạch |
| 4 | `EPIC-021B` & `EPIC-021C` (`incomplete/EPIC-021B*.md`, `EPIC-021C*.md`) & `README.md`/`TRACKING.md` | Điền đủ dòng mã mục tiêu, ký hiệu, `Invariants to preserve`, bảng kế hoạch & kiểm định, đặt `Readiness: Ready` | B và C vượt qua `check_docs.py` DoR không lỗi |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu phát hiện hạng mục nào trong 4 mục bắt buộc phải sửa `core/` trái với [D-076](../../../../Docs/Decisions/D-076_vidkit-no-hard-assumptions.md) hoặc cần thêm thư viện ngoài, dừng lại đề xuất tách mục đó sang proposal mới cho Owner.
- **Stop conditions:** Dừng ngay và báo cáo nếu: (1) thiết kế đòi hỏi cài thư viện bên thứ ba; (2) hợp đồng mới phá vỡ tính tương thích ngược của ảnh vàng hiện có; (3) phát hiện xung đột chưa có quyết định chủ dự án.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/SPEC.md`, `CONTRACTS.md`, `modules/project.md`, `modules/fx.md`, `modules/qa.md`, `Docs/VOCABULARY/README.md` | Thêm `VK-85..88`, thiết kế và thuật ngữ đồng bộ |
| `Docs/Decisions/` & `Docs/README.md` | Hồ sơ quyết định thiết kế mới |
| `Tasks/epics/EPIC-021_.../incomplete/EPIC-021B*.md`, `EPIC-021C*.md` | Hợp đồng `Execution` đạt chuẩn `Ready` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 .github/scripts/check_docs.py --diff` | Kiểm đủ `VK-85..88` và liên kết Glossary hợp lệ, 0 lỗi | 2026-11-24: `VK-85..88` đã thêm vào `SPEC.md` & `VOCABULARY/README.md` | Pass |
| 2 | Kiểm tra sơ đồ Mermaid và ranh giới mô-đun trong `modules/project.md`, `modules/fx.md`, `modules/qa.md` đối chiếu `.agents/rules/vidkit-code-rules.md` | 0 vi phạm chiều phụ thuộc, mọi thay đổi có ca test kế hoạch | 2026-11-24: cập nhật bảng hợp đồng `project.md`, `fx.md`, `qa.md` giữ nguyên chiều phụ thuộc DI | Pass |
| 3 | `python3 .github/scripts/status_page.py && python3 .github/scripts/check_docs.py --skip-tests` | `EPIC-021B` và `EPIC-021C` ở trạng thái `Readiness: Ready` vượt toàn bộ `DoR-1..DoR-7`, exit 0 | 2026-11-24: `D-154` đã ghi, B & C nâng `Ready` | Pass |

- **Independent review:** Chuyển sang `EPIC-021F` sau khi hoàn thành `B` và `C`.

## Notes (written when done)
Đã hoàn tất đặc tả `VK-85..VK-88`, ghi [D-154](../../../../Docs/Decisions/D-154_vidkit-ep2-audio-alpha-and-map-upgrades.md), cập nhật từ điển và mở khóa `Readiness: Ready` cho `EPIC-021B` và `EPIC-021C`.
