# Bộ Asset Khởi Điểm từ Owner (`SPIKE-01 — A Village in Motion`)

- **Ngày tiếp nhận:** 2026-11-29 (do Owner cung cấp trực tiếp khi mở [EPIC-027](../../../../../../../Tasks/epics/EPIC-027_motion-comic-spike-village-in-motion/README.md))
- **Ràng buộc lịch sử (`D-097`, `CH-16`):** Đây là **Technical & Artistic Spike minh họa tổng hợp** nhằm kiểm chứng năng lực animation lập trình bằng code và độ đồng bộ hội họa; **không** đại diện cho một sự kiện lịch sử hay đơn vị cụ thể nào. Mọi tệp đều dưới `50 MiB` (`D-028`).

## 1. Danh mục 11 ảnh gốc do Owner cung cấp

| Tệp | Vai trò quan sát được | Trạng thái cho Animation lập trình (`EPIC-027B`) |
| :--- | :--- | :--- |
| [seed_01_style-board_strategic-hamlet.jpg](seed_01_style-board_strategic-hamlet.jpg) | Bảng tổng hợp phong cách *Ligne-Claire* + 10 nhóm thành phần minh họa + bảng màu | Dùng tham chiếu Art Bible (`seed_01` có chữ minh họa *"Ấp Chiến Lược Bình Hòa, 1963"* — chỉ dùng làm tham chiếu mỹ thuật) |
| [seed_02_bg_village-dirt-road-sunset.jpg](seed_02_bg_village-dirt-road-sunset.jpg) | **Background sạch `16:9`** (đường đất làng quê, ruộng lúa, nhà mái lá, hàng rào tre, rặng dừa, ánh chiều, **không chứa nhân vật hay xe**) | Sẵn sàng làm nền cơ sở hoặc tách lớp parallax xa/trung (`Layer 0–2`) |
| [seed_03_master_paddy-jeep-buffalo-farmer.jpg](seed_03_master_paddy-jeep-buffalo-farmer.jpg) | **Master Scene / Hero Frame #1** (đồng lúa, trâu, xe Jeep trên đường đất, nông dân gánh rổ, nhà sàn, trực thăng xa, cột khói chân trời) | Khung tham chiếu tổng thể cảnh `0–20s`; cần dẫn xuất tách riêng nền sạch / xe / chuỗi bước đi |
| [seed_04_prop_stilt-huts-cluster.jpg](seed_04_prop_stilt-huts-cluster.jpg) | Cụm nhà sàn mái lá tách trên nền kem trơn | Cần tách alpha `RGBA` + cắt rời từng căn/cây nếu xếp parallax |
| [seed_05_master_village-market-well-truck.jpg](seed_05_master_village-market-well-truck.jpg) | **Master Scene #2** (sạp hàng, hai người gánh đi chợ, xe tải, cầu gỗ, giếng nước, xe đạp tựa cây, khói bếp) | Tham chiếu cảnh sinh hoạt + khói bếp + chiều sâu nhiều lớp |
| [seed_06_char_woman-walking-basket-right.jpg](seed_06_char_woman-walking-basket-right.jpg) | **Character pose đơn** (phụ nữ áo bà ba, nón lá, xách rổ, bước đi hướng phải, nền sáng trơn) | Mới có **1 dáng đơn** (`1 frame`); cần tách `RGBA` + gen thêm chuỗi tư thế `WalkCycle` đồng bộ đúng nhân vật này + gán neo bàn chân |
| [seed_07_master_canal-boy-boat-lamp.jpg](seed_07_master_canal-boy-boat-lamp.jpg) | **Master Scene #3** (đèn dầu hắt sáng trong nhà, bé trai chạy, xuồng trên rạch, mây dông chuyển chiều tối) | Tham chiếu tốt cho cảnh chuyển ánh sáng chiều tối `20–30s` (đèn dầu, mây tối) |
| [seed_08_char_woman-walking-buckets-left.jpg](seed_08_char_woman-walking-buckets-left.jpg) | **Character pose đơn** (phụ nữ gánh đôi thùng nước, góc 3/4 hướng trái, nền sáng trơn) | Mới có **1 dáng đơn**; cần tách `RGBA` + gen thêm chuỗi `WalkCycle` nếu đưa vào cảnh đi bộ |
| [seed_09_master_courtyard-temple-jeep-dog.jpg](seed_09_master_courtyard-temple-jeep-dog.jpg) | **Master Scene #4** (sân đình, cổng mái ngói, xe Jeep đỗ, người giặt áo bên chum nước, chó nằm, xe đạp, tia nắng) | Tham chiếu ánh sáng nắng xiên qua tán cây |
| [seed_10_vehicle_military-jeep-3q.jpg](seed_10_vehicle_military-jeep-3q.jpg) | Xe Jeep quân sự góc `3/4` trên nền kem | Góc `3/4` khiến bánh xe dính khối phối cảnh với thân xe; cần cân nhắc gen thêm góc ngang/chéo tách bánh riêng (`chassis` + `wheel_front` + `wheel_rear`) nếu muốn bánh quay thật khi chạy |
| [seed_11_veg_coconut-palm-banana.jpg](seed_11_veg_coconut-palm-banana.jpg) | Cây dừa + bụi chuối/cỏ trên nền trắng tinh | Sẵn sàng tách `RGBA` + phân vùng thân/tàu lá để rung gió (`WindMotion`) |

## 2. Những thứ còn thiếu cần bổ sung ở `EPIC-027B`
1. **Chuỗi tư thế đi bộ (`WalkCycle`):** Sinh ít nhất `4–6` khung bước đi nhất quán cho cùng 1 nhân vật (dẫn xuất trực tiếp từ `seed_06` hoặc `seed_08`), không trượt chân (`foot anchors` trong metadata).
2. **Xe chuyển động tách bánh (`VehicleMotion`):** Thân xe (`chassis`) + bánh xe (`wheel`) tách rời hoặc góc chạy phù hợp phối cảnh đường làng `seed_02`/`seed_03`.
3. **Các lớp môi trường & ánh sáng động (`20–30s` + VFX):** Lớp bầu trời/mây chiều tách rời, lớp khói bếp/bụi đường kênh Alpha thực, ánh sáng đèn dầu (`glow`/`flicker`) và lớp tiền cảnh (`Foreground RGBA`) để che khuất tự nhiên khi nhân vật/xe đi ngang.
