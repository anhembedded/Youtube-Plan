# EPIC-018E: Cập nhật danh mục FX, tài liệu USAGE/fx.md và xuất khung thử S01, S07, S08, S23, S24, S31

> **Executor rules (đọc trước khi làm):**
> - Chỉ làm đúng những gì ghi trong file này. Không refactor, không "tiện tay" sửa thêm.
> - Chỉ sửa/tạo các file liệt kê trong mục Scope.
> - Gặp gì không rõ hoặc mâu thuẫn → DỪNG và báo cáo theo mục "If stuck". Không đoán.

---

## 0. Meta
- **Depends on:** EPIC-018A, EPIC-018B, EPIC-018C, EPIC-018D
- **Blocks:** none
- **Estimated size:** M: 100–180 dòng

## 1. Goal
Đồng bộ danh mục hiệu ứng (`tools/vidkit/docs/fx/README.md`, `tools/vidkit/docs/modules/fx.md`, `tools/vidkit/docs/USAGE.md`, `amn_fx_demo_specs.py`) với các tính năng mới của `EPIC-018A..D` (`map_style: "dark"`, `FX-17` `rect`, `FX-24` `DocumentHighlight`, `FX-25` `ArtilleryFlash`), đảm bảo `test_catalogue.py` xanh 100% và xuất 6 khung hình thử (`S01`, `S07`, `S08`, `S23`, `S24`, `S31`) để owner duyệt bằng mắt theo `PRO-006`.

## 2. Context

- **Files liên quan:**
  - `tools/vidkit/docs/fx/README.md`: bảng danh mục chính thức các hiệu ứng `FX-01` đến `FX-25` (được kiểm tự động bởi `tests/module/fx/test_catalogue.py`).
  - `tools/vidkit/vidkit/project/impl/amn_fx_demo_specs.py`: danh sách demo spec cho từng `FX-nn` (cũng được kiểm bởi `test_catalogue.py`).
  - `tools/vidkit/docs/modules/fx.md`: tài liệu thiết kế mô-đun `fx` (sơ đồ Mermaid và bảng hợp đồng công khai mục 3).
  - `tools/vidkit/docs/USAGE.md`: hướng dẫn khóa `pack.json` và `scenes.json`.
  - `tools/vidkit/tests/module/fx/test_catalogue.py`: test đối chiếu mã nguồn `Effect` với `docs/fx/README.md` và `amn_fx_demo_specs.py`.
- **Code hiện tại cần biết:**
  ```python
  # tools/vidkit/tests/module/fx/test_catalogue.py
  # Kiểm tra mọi lớp kế thừa Effect phải có mã FX-nn liên tiếp không trùng,
  # khớp với bảng trong tools/vidkit/docs/fx/README.md và AmnFxDemoSpecs.
  ```
- **Quy ước của project:**
  - `test_catalogue.py` bắt buộc mọi `FX-nn` từ `FX-01` đến `FX-25` (trừ `FX-11` ở `scene`) phải có dòng trong bảng của `tools/vidkit/docs/fx/README.md` và có demo spec trong `amn_fx_demo_specs.py`.
  - Các khung thử xuất ra thư mục `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/theme-trial/` phải dưới 50 MiB mỗi file (chuẩn JPG hoặc PNG nhẹ).

## 3. Scope
- **Tạo mới:**
  - `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/theme-trial/PRO006_S01_dark-map.jpg`
  - `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/theme-trial/PRO006_S07_radar-inset.jpg`
  - `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/theme-trial/PRO006_S08_doc-underline.jpg`
  - `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/theme-trial/PRO006_S23_radar-inset-2.jpg`
  - `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/theme-trial/PRO006_S24_artillery-flash.jpg`
  - `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/theme-trial/PRO006_S31_doc-highlight.jpg`
- **Được sửa:**
  - `tools/vidkit/docs/fx/README.md`: thêm dòng `FX-24` (`DocumentHighlight`) và `FX-25` (`ArtilleryFlash`), cập nhật mô tả `FX-08` (`MapPlate` kiểu tối) và `FX-17` (`rect` góc khung).
  - `tools/vidkit/vidkit/project/impl/amn_fx_demo_specs.py`: thêm demo spec cho `FX-24` và `FX-25`.
  - `tools/vidkit/docs/modules/fx.md`: cập nhật sơ đồ class Mermaid và bảng hợp đồng công khai mục 3 cho `MapStyle`, `FootageLayer(..., rect)`, `DocumentHighlight` (`FX-24`), `ArtilleryFlash` (`FX-25`).
  - `tools/vidkit/docs/USAGE.md`: bổ sung ví dụ khóa `"map_style": "dark"` trong `pack.json`, `"rect"` trong `FX-17`, `"FX-24"` và `"FX-25"` trong `scenes.json`.
- **KHÔNG được động vào:**
  - Logic cài đặt của `EPIC-018A..D` ngoài `amn_fx_demo_specs.py`.

## 4. Interface / Contract

| File / Artifact | Expected content |
|-----------------|------------------|
| `tools/vidkit/docs/fx/README.md` | Có đủ `FX-01` đến `FX-25` không đứt quãng; `FX-24` là `Document highlight`, `FX-25` là `Artillery flash` |
| `amn_fx_demo_specs.py` | `AmnFxDemoSpecs().specs(...)` trả về đủ demo cho cả `FX-24` và `FX-25` |
| `PRO006_S01..S31_*.jpg` | 6 ảnh khung thử `1920x1080` dựng bằng `vidkit` minh họa trực quan 6 cảnh đã chấm trong `PRO-006` |

## 5. Steps
1. Cập nhật bảng danh mục trong `tools/vidkit/docs/fx/README.md` thêm `FX-24` (`Document highlight`) và `FX-25` (`Artillery flash`), đồng thời ghi chú kiểu nền tối ở `FX-08` và `rect` ở `FX-17`.
2. Cập nhật `tools/vidkit/vidkit/project/impl/amn_fx_demo_specs.py` để thêm 2 demo cho `FX-24` và `FX-25`.
3. Cập nhật `tools/vidkit/docs/modules/fx.md` và `tools/vidkit/docs/USAGE.md`.
4. Dựng 6 khung hình thử `1920x1080` (`PRO006_S01_dark-map.jpg`, `PRO006_S07_radar-inset.jpg`, `PRO006_S08_doc-underline.jpg`, `PRO006_S23_radar-inset-2.jpg`, `PRO006_S24_artillery-flash.jpg`, `PRO006_S31_doc-highlight.jpg`) bằng các lớp hiệu ứng của `vidkit` với gói `AMN-13` và lưu vào `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/theme-trial/`.
5. Chạy toàn bộ test suite (`test_catalogue.py`, `run_tests.py`) và `check_docs.py --diff --skip-tests`.

## 6. Constraints
- Ngôn ngữ / phiên bản: Python >= 3.12.
- Thư viện được dùng: stdlib + `Pillow`. **Không thêm dependency mới.**
- Không dùng từ ngữ quy trình nội bộ của AI trong tài liệu dự án dưới `Docs/` hoặc `Tasks/`.

## 7. Pitfalls / Edge cases
- **Kiểm tra tên `title` trong `docs/fx/README.md`:** `test_catalogue.py` so khớp `cls.fx_id` và `cls.title` trong bảng `docs/fx/README.md`, nên cột tên trong `docs/fx/README.md` phải khớp chính xác với `DocumentHighlight.title` (`"Document highlight"`) và `ArtilleryFlash.title` (`"Artillery flash"`).
- **Giới hạn số dòng của `amn_fx_demo_specs.py`:** kiểm tra độ dài file và hàm trong `amn_fx_demo_specs.py` không vượt quá 400 dòng / 40 dòng mỗi hàm.

## 8. Acceptance criteria
- [ ] `tests.module.fx.test_catalogue` pass 100%.
- [ ] `tools/vidkit/docs/modules/fx.md` và `tools/vidkit/docs/USAGE.md` mô tả đầy đủ `map_style`, `FX-17 rect`, `FX-24`, `FX-25`.
- [ ] 6 ảnh khung thử `PRO006_S01..S31_*.jpg` tồn tại, đúng khổ `1920x1080`, dung lượng > 10 KB và < 5 MiB mỗi ảnh.
- [ ] Test mới pass.
- [ ] Test cũ không vỡ.
- [ ] Không có file nào ngoài Scope bị thay đổi.

## 9. Verify
```bash
cd tools/vidkit && python -m unittest tests.module.fx.test_catalogue tests.module.fx.test_layer_contract   # expected: OK
python .github/scripts/check_docs.py --full   # expected: unit, module, integration OK
```

## 10. If stuck
Dừng lại, không tự ứng biến. Trả về báo cáo theo format ở mục 11, với `Status: BLOCKED`.

## 11. Report format (executor trả về khi xong)
```markdown
**Status:** DONE | BLOCKED
**Files changed:**
- <path>: <tóm tắt thay đổi>
**Verify output:** <kết quả chạy lệnh ở mục 9>
**Acceptance:** <tick từng tiêu chí ở mục 8>
**Issues / Notes:** <lỗi gặp phải, điểm cần planner xem lại>
```
