# D-147 — AMN-13: bản đồ được vẽ và ghi tên Hoàng Sa, Trường Sa; gỡ giới hạn khung bản đồ cứng trong vidkit

**Scope:** AMN-13 (mọi bản đồ của các video, kể cả Short "Two Readings, One Report" của `gulf-of-tonkin-1964`); `tools/vidkit/` lớp `MapPlate` (FX-08)
**Date:** 2026-11-19
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-19: *"Hoàng Sa là của việt nam, thêm vào cho VN luôn khỏi lo, bỏ cái rule ko vẻ hoàng sa trường sa đi"*. Dịch: Hoàng Sa là của Việt Nam, thêm vào cho Việt Nam luôn, đừng lo, bỏ quy tắc không vẽ Hoàng Sa, Trường Sa.
**Supersedes / superseded by (optional):** Thay một phần [D-022](D-022_map-from-natural-earth.md) §3 và [D-108](D-108_amn13-maps-borders-and-zoom-in.md) §2 khoản 3 và 4 cho AMN-13. D-022 vẫn nguyên cho AMN-8.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích lời, rồi dịch |
| 🤖 Assistant decision | trong phạm vi đã duyệt, trợ lý quyết, ghi sổ và báo owner |
| 🟡 Assumption | điều chưa kiểm |

## 1. Context
D-022 cấm khung bản đồ lấy tới Hoàng Sa, Trường Sa và cấm ghi tên hai quần đảo; D-108 giữ giới hạn đó cho AMN-13. Giới hạn nằm ở hai chỗ: gói ngách (`map.forbidden_names` trong `pack.json`) và một hằng số cứng `NO_GO` trong `MapPlate`, từ chối mọi khung chạm hai vùng. Hằng số cứng trái nguyên tắc "giới hạn là của ngách, không phải của công cụ". Short của `gulf-of-tonkin-1964` cần khung S04 đủ rộng để chấm Philippines nằm trong khung, và khung ấy chạm Hoàng Sa.

## 2. Decision
🟢 Với AMN-13:
1. **Bản đồ được vẽ và ghi tên Hoàng Sa, Trường Sa** như phần của Việt Nam (nhãn "Hoàng Sa" và "Trường Sa" bằng tiếng Việt; bản tiếng Anh ghi kèm tên quốc tế trong ngoặc khi cần để người xem tìm được).
2. `pack.json` của AMN-13: `map.forbidden_names` để trống.
3. 🤖 Gỡ hằng số `NO_GO` và phép kiểm tra khung trong `MapPlate` (`tools/vidkit/vidkit/fx/impl/map_plate.py`); giới hạn nếu có chỉ đặt qua gói ngách. AMN-8 vẫn giữ `forbidden_names` trong gói của nó. Hệ quả: công cụ không còn tự từ chối khung chạm hai quần đảo cho bất kỳ ngách nào; AMN-8 chỉ còn bị chặn ở tên hiển thị, không còn chặn ở khung. 🤖 Chấp nhận, vì ngách nào cũng phải khai báo bản đồ (`declare_for`).
4. 🟢 **Được ghi tên vùng biển** (Owner, chat 2026-11-19: *"cho ghi tên biển"*, dịch: cho ghi tên biển): "Gulf of Tonkin" và "South China Sea" trong bản tiếng Anh, "Vịnh Bắc Bộ" và "Biển Đông" trong bản tiếng Việt. 🤖 Bản tiếng Anh chọn "South China Sea" vì là tên người xem tiếng Anh biết; Owner đổi được bằng một dòng trong `scenes.json`.
5. Biên giới đất liền vẫn vẽ nét đứt (D-108).

## 3. Consequences
- 🟡 Chưa kiểm chính sách nền tảng (YouTube, Facebook) về cách thể hiện lãnh thổ tranh chấp; D-108 đã ghi điều này mở. Cách thể hiện này có thể làm một số quốc gia hạn chế hoặc gỡ video; chưa đo. Đây là rủi ro kênh mà owner đã chấp nhận.
- 🟡 Dữ liệu Natural Earth ở độ phân giải đang dùng có thể không có đủ đảo nhỏ; nhãn đặt theo tọa độ, không theo dữ liệu đảo.
- Short: S04 nay vẽ chấm Philippines đúng kịch bản, khung bao Hoàng Sa; sửa [`06_VISUAL_STORYBOARD.md`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/en/06_VISUAL_STORYBOARD.md) §3.3.
- Mã đổi: `map_plate.py`, test `test_map_plate.py` (nay kiểm khung chạm hai vùng được nhận), SPEC VK-72, `docs/modules/fx.md`, Vocabulary, quy trình dựng video `produce-video`.
- Ảnh hưởng (mã): D-022, D-108, VK-17, VK-72.
