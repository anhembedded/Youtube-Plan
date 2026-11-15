# D-108 — AMN-13: bản đồ có đường biên giới và luôn zoom từ cao xuống nơi đang nói tới

**Scope:** AMN-13; mọi bản đồ của video Vịnh Bắc Bộ và các video sau của ngách; thay một phần giới hạn bản đồ của [D-022](D-022_map-from-natural-earth.md) và D-084 cho AMN-13
**Date:** 2026-11-15
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-15: *"rule mới. bản đồ phải có đường lảnh thổ, vào zoom từ cao xuống để ng ta biết mình đanh ở đâu."* (SRC-410)

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích lời |
| 🟡 Assumption | điều chưa kiểm |

## 1. Context
D-022 cho bản đồ chỉ có bờ biển, không biên giới quốc gia (và D-084 cho bản tiếng Anh). Bản đồ cỡ vịnh không giúp người xem biết đang ở đâu.

## 2. Decision
🟢 Với AMN-13:
1. **Bản đồ vẽ đường biên giới đất liền giữa các nước** (Natural Earth `admin_0_boundary_lines_land`, miền công cộng) cùng tên nước.
2. **Mở đầu bằng zoom từ cao xuống**: ba cấp (châu Á, Việt Nam, vịnh Bắc Bộ), camera của FX-02 đi từ toàn cảnh tới nơi đang nói; script `.agents/skills/produce-video/scripts/maps_zoom.py`.
3. **Giữ nguyên các giới hạn khác của D-022**: không tên biển, không ghi tên hay tô sáng Hoàng Sa, Trường Sa; khung bản đồ không lấy tới hai quần đảo này. 🟡 Bản đồ châu Á rộng có thể hiện các điểm đảo nhỏ trong dữ liệu; chưa kiểm từng điểm và chưa kiểm chính sách nền tảng về cách thể hiện lãnh thổ.
4. `pack.json` của AMN-13: `map.forbidden_layers` để trống; `forbidden_names` giữ nguyên.

## 3. Consequences
- Pilot-Brief PB-11 đổi theo; `VA-60` đến `VA-62` là ba cấp bản đồ.
- Ảnh hưởng (mã): D-022, D-084, D-096, PB-11, SRC-410.
