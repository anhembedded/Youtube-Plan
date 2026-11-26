# D-159 — AMN-8: Bản tiếng Anh (`en`) của video cũng được vẽ đường biên giới quốc gia trên đất liền (sửa D-084)

**Scope:** AMN-8 (`pack.json` mục `map.layers_allowed_in`), `tools/vidkit` (`VK-17`), mọi bản đồ `FX-08` bản tiếng Anh từ tập `silk-road-persia-tang-nara-2026` trở đi
**Date:** 2026-11-26
**Status:** Accepted
**Decided by:** The owner: *"bản đồ phải có đường biên giới, ko thì hình rất đơn điệu"* và chọn phương án **"A."** (cập nhật `D-084` và `AMN-8/pack.json` cho phép biên giới đất liền trên cả bản `en`, giữ nguyên cấm 4 tên đảo theo `D-022`; chat, 2026-11-26).

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích nguyên văn câu chốt |

## 1. Context
[D-084](D-084_amn8-borders-allowed-in-vietnamese-cut.md) trước đây chỉ mở ngoại lệ vẽ đường biên giới quốc gia cho bản tiếng Việt (`vi`), còn bản tiếng Anh (`en`) bị chặn ở `PolicyMapChecker` (`MAP-LAYER`) theo giới hạn cũ của [D-022](D-022_map-from-natural-earth.md). Khi rà gói tiền kỳ tập dài `16:9` *How Persian Art Hid Inside Tang China & Nara Japan* (`silk-road-persia-tang-nara-2026`), bản đồ lục địa Á–Âu không có đường biên giới bị đánh giá là đơn điệu và khó định vị vùng lịch sử (Ba Tư / Iraq / Trung Á / Trung Hoa / Triều Tiên / Nhật Bản), nên owner chỉ đạo bắt buộc phải có đường biên giới và chọn **Option A** để đồng bộ ngay từ `AMN-8/pack.json`.

## 2. Decision
🟢 **Mở rộng ngoại lệ biên giới đất liền sang cả bản tiếng Anh (`en`) của `AMN-8`:**
1. Mục `map.layers_allowed_in` trong `Docs/Niches/AMN-8_Museum-Object-Stories/pack.json` cấp phép cả `"vi"` và `"en"` được dùng các lớp `country_borders`, `admin_0_boundary_lines_land`, `admin_0_countries_outline` (Natural Earth PD).
2. **Giữ nguyên lệnh cấm tuyệt đối ở mọi ngôn ngữ (`en`, `vi`, khác):** `forbidden_names` (`Hoàng Sa`, `Trường Sa`, `Paracel Islands`, `Spratly Islands`) theo `D-022`, và các ngôn ngữ không nằm trong danh sách cho phép vẫn bị `PolicyMapChecker` từ chối.

## 3. Consequences
- Cập nhật `Docs/Niches/AMN-8_Museum-Object-Stories/pack.json`, [`tools/vidkit/tests/module/project/test_niche_pack.py`](../../tools/vidkit/tests/module/project/test_niche_pack.py), [`tools/vidkit/docs/SPEC.md`](../../tools/vidkit/docs/SPEC.md) (`VK-17`), và ghi chú kế thừa tại [D-084](D-084_amn8-borders-allowed-in-vietnamese-cut.md).
- Gói tiền kỳ `silk-road-persia-tang-nara-2026/long/en` hợp thức hóa toàn bộ `5` bản đồ tràn viền `VA-19a..e` để bước thẳng sang `FX-08` động khi dựng `vidkit` ở Tầng 8 (còn chờ file giọng đọc từ owner).
- Ảnh hưởng (mã): D-022, D-084, VK-17, `VD-04`.
