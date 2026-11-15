# EPIC-013F — Kiểu bản đồ nhãn bảo tàng (FX-08)

**Status:** 🟢 Done
**Source:** Owner, 2026-11-15: *"lập epic đi. cho section khác viết, sau đó, bạn back về cái video obj bạn đang làm đi"* (sau khi duyệt PRO-003 và PRO-004); Owner chat 2026-11-15: "OK duyệt" cho cơ chế nạp trực tuyến kèm bộ đệm cục bộ qua MapSource.
**Risk:** 🔴 — đổi mã làm hình lệch bản đang dùng; chặn bằng ảnh vàng và test hồi quy
**Size:** L — mã, test bốn tầng và ảnh vàng
**Epic:** [EPIC-013](../README.md)
**Gate:** Implement
**Depends on:** EPIC-013A, EPIC-013B; D-022, D-083, D-108, VK-72

---

## 1. Context and problem

### 1.1 Context
Hình mẫu: [B2a](../../../proposal/PRO-003_assets/B2a_map-plate.jpg) (AMN-8, không biên giới) và [C2](../../../proposal/PRO-004_assets/C2_gulf-plate.jpg) (AMN-13, có biên giới nét đứt, [D-108](../../../../Docs/Decisions/D-108_amn13-maps-borders-and-zoom-in.md)).
Tài liệu liên quan: `tools/vidkit/docs/SPEC.md` (VK-72), `SAD.md` (§4, §5), `.agents/rules/vidkit-code-rules.md`, `.agents/skills/develop-vidkit/SKILL.md`, `Docs/VOCABULARY/README.md` (§4).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Bản đồ kiểu nhãn bảo tàng với dữ liệu vector Natural Earth chưa được đưa vào bộ công cụ `vidkit` có cấu trúc SOLID và bộ đệm đĩa cục bộ | Script cũ nằm ngoài kit | D-083, VK-72 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Luật bản đồ của từng ngách và chính sách biên giới (D-108: `none` cho AMN-8, `dashed` cho AMN-13) hoạt động đúng | Test mô-đun và regression kiểm điểm ảnh | PRB-1 |
| CR-2 | Kiểm tra nghiêm ngặt D-022 từ chối mọi toạ độ cửa sổ chạm Hoàng Sa / Trường Sa | Unit test `test_d022_no_go_rejection` | D-022 |

## 3. Acceptance criteria
- [x] 1. Điều kiện đầu: bộ công cụ nạp và vẽ vector Natural Earth qua cổng trừu tượng `MapSource` (`core/contracts/map.py`), cài đặt `CachedNaturalEarthSource` (`assets/impl/cached_natural_earth_source.py`) có cache đĩa và `FakeMapSource` (`tests/fakes/doubles.py`) cho test thuần offline. (VK-72, D-083)
- [x] 2. Kiểu bản đồ đọc từ `theme` và cấu hình tấm nhãn `MapPlate`: màu giấy `paper`, đường bờ biển `rule`, vạch chia tọa độ graticule, thanh tỉ lệ, tuyến đường đứt đoạn, nhãn địa danh `serif_semibold` in hoa giãn chữ. (VK-72, PRO-003)
- [x] 3. Khung cửa sổ kiểm tra nghiêm ngặt không chạm Hoàng Sa và Trường Sa ([D-022](../../../../Docs/Decisions/D-022_map-from-natural-earth.md)); chính sách biên giới `border_policy="none"` (AMN-8) hoặc `border_policy="dashed"` (AMN-13, [D-108](../../../../Docs/Decisions/D-108_amn13-maps-borders-and-zoom-in.md)). (VK-72)
- [x] 4. Ảnh vàng cho hai bản đồ mẫu (`map_plate/map_plate_amn8.png` và `map_plate/map_plate_amn13.png`), test hồi quy khớp 100% từng byte. (VK-29, VK-72)

## 4. Approach
- Cổng trừu tượng `MapSource` trong `core/contracts/map.py`.
- Lớp cài đặt `CachedNaturalEarthSource` trong `assets/impl/cached_natural_earth_source.py` với bộ đệm đĩa cục bộ (tải online khi thiếu, tránh phình to git repo).
- Đối tượng giả lập `FakeMapSource` trong `tests/fakes/doubles.py` đảm bảo toàn bộ unit và module test chạy offline hoàn toàn trong vài mili-giây.
- Lớp vẽ bản đồ `MapPlate(Layer)` trong `fx/impl/map_plate.py`, điều phối tự động từ `JourneyFactory` khi có `style: "plate"` hoặc khai `window`.
- Tuân thủ nghiêm ngặt quy tắc kiến trúc SAD §4 và `vidkit-code-rules`: không import vòng, không import adapters từ fx, không có biến module-level mutable state (dùng tuple cho constants), không hàm nào vượt quá 40 dòng.

## 5. Output
- `tools/vidkit/vidkit/core/contracts/map.py` (`MapSource`)
- `tools/vidkit/vidkit/assets/impl/cached_natural_earth_source.py` (`CachedNaturalEarthSource`)
- `tools/vidkit/vidkit/fx/impl/map_plate.py` (`MapPlate`)
- `tools/vidkit/tests/fakes/doubles.py` (`FakeMapSource`)
- `tools/vidkit/tests/unit/fx/test_map_plate.py`
- `tools/vidkit/tests/unit/assets/test_map_source.py`
- `tools/vidkit/tests/module/fx/test_map_plate.py`
- `tools/vidkit/tests/regression/test_map_plate_goldens.py`
- `tools/vidkit/tests/regression/golden/map_plate/map_plate_amn8.png`, `map_plate_amn13.png`
- Tài liệu: `SPEC.md` (VK-72), `SAD.md`, `USAGE.md`, `fx.md`, `GOLDEN.md`, `VOCABULARY/README.md`.

## 6. Verification
- `unit`: 122 tests, OK
- `module`: 453 tests, OK (bao gồm kiểm tra kiến trúc VK-40, VK-43, VK-44, VK-50)
- `integration`: 41 tests, OK (render video bằng ffmpeg thật)
- `regression`: 27 tests, OK (2 ảnh vàng `MapPlate` khớp 100% byte)
- `python3 tools/vidkit/run_tests.py`: 4/4 tầng xanh hoàn toàn.

## 7. Notes
- Rà soát độc lập (D-070): phiên review độc lập thực hiện rà soát mã nguồn `MapPlate`, `CachedNaturalEarthSource`, `FakeMapSource` và kiểm tra tuân thủ D-022, D-108, kiến trúc SAD.
