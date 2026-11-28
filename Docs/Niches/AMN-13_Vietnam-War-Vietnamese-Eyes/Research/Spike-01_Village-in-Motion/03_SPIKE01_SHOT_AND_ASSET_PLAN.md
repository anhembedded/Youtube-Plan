# 03 — Đặc Tả Cảnh `SPIKE-01` (`30s`) & Kế Hoạch Tài Sản Đầu Vào

- **Tên thử nghiệm:** `SPIKE-01 — A Village in Motion` (`1920×1080`, `24 fps`, `30.0 giây` / `720 khung`, kênh `AMN-13 VI` — minh họa tổng hợp thuần kỹ thuật, `D-097`).
- **Engine chính:** `tools/vidkit/remotion/` (`D-171`, `VK-91`), xuất chuỗi PNG/MP4 có phối âm qua `vidkit`.

---

## 1. Cấu trúc 3 phân đoạn (`0–30s`) & tùy chọn clip VFX `5s`

| Cảnh `vidkit` | Thời gian | Nội dung trực quan | Component Remotion cần dựng | Âm thanh (`AMB` / `SFX`) |
| :--- | :--- | :--- | :--- | :--- |
| **`SC-1`** (`8.0s`) | `0–8s` | Toàn cảnh đường làng quê miền Nam lúc xế nắng: bầu trời mây trôi chậm, rặng núi/cây xa – nhà tranh trung cảnh – hàng rào & bụi chuối tiền cảnh lướt parallax, lá dừa rung nhẹ theo gió, khói bếp bay lên từ mái nhà | `LayeredScene` (4 tầng parallax), `CameraRig` (pan/push chậm mượt), `WindMotion` (tàu lá dừa), `ParticleEmitter` (khói bếp seed tất định) | Gió nhẹ qua lá, tiếng chim/dế đồng quê, âm nền làng quê êm (`AMB-FIELD <= -20 dB`) |
| **`SC-2`** (`12.0s`) | `8–20s` | Đoạn đường đất sinh hoạt: người phụ nữ gánh/xách rổ bước đi thật trên mép đường (chân chạm đất không trượt), xe Jeep chạy ngang từ trung cảnh đi qua sau bụi cỏ tiền cảnh (`occlusion`), kéo vệt bụi nhẹ và bóng đổ tiếp đất | `SpriteActor` + `WalkCycle` (4–6 khung sải bước + `foot_anchor`), `VehicleMotion` (thân xe + bánh quay + nhún nhẹ), bóng đổ tách lớp, `ParticleEmitter` (bụi lăn bánh), `Foreground` che khuất | Tiếng bước chân trên đường đất khớp nhịp bước, tiếng động cơ xe Jeep chạy qua (pan/âm lượng đổi theo khoảng cách) |
| **`SC-3`** (`10.0s`) | `20–30s` | Khung cảnh chuyển sang chạng vạng chiều tối: trời ngả xanh xám, nắng xiên tắt dần, bên trong hiên nhà tranh bật sáng ngọn đèn dầu hắt ánh vàng cam lên vách tre và mặt sân | `ColorGrade` (nội suy LUT/nhiệt màu ngày → chiều tối), `DynamicLighting` (đèn dầu lập lòe theo seed, ánh hắt ấm trên mái hiên & sân) | Gió chiều đổi sang tiếng dế/côn trùng tối, tiếng lửa đèn dầu nhẹ |
| *(Tùy chọn tách riêng)* `VFX-5S` | `5.0s` | Clip độc lập ngoài `SPIKE-01`: thử chớp sáng, cột khói cuộn và vụ nổ minh họa *Ligne-Claire* đồng bộ tiếng động (chỉ thử kỹ thuật, không gắn tên trận đánh) | `ParticleEmitter` + flash overlay + screen shake nhẹ | `SFX` tiếng nổ + vọng khói đồng bộ đúng khung nổ |

---

## 2. Kiểm toán 11 ảnh Seed & Danh sách cần dẫn xuất ở `EPIC-027B`

| Thành phần cần cho `SPIKE-01` | Ảnh Seed đang có | Tình trạng & Việc cần làm ở `EPIC-027B` |
| :--- | :--- | :--- |
| **1. Background & Mây trời (`0–30s`)** | `seed_02_bg_village-dirt-road-sunset.jpg` | **Dùng được ngay làm nền chính:** cần tách thêm `sky_layer` (mây trời trôi độc lập) và `ground_path` sạch nếu tách độ sâu parallax xa – trung – gần |
| **2. Cây cối đung đưa (`WindMotion`)** | `seed_11_veg_coconut-palm-banana.jpg` | **Sẵn tách Alpha:** tách riêng cây dừa và bụi chuối/cỏ tiền cảnh thành PNG `RGBA`; đánh dấu vùng gốc cố định để nghiêng/lắc phần tán lá |
| **3. Nhà tranh & Hàng rào tiền cảnh** | `seed_04_prop_stilt-huts-cluster.jpg`, cắt từ `seed_02`/`seed_07` | Tách `RGBA` cụm nhà sàn (`seed_04`) và tạo **1 lớp `Foreground` hàng rào/bụi cỏ** nằm phía trước đường xe chạy (`Z > actor/vehicle`) |
| **4. Nhân vật đi bộ (`WalkCycle`)** | `seed_06` (xách rổ phải), `seed_08` (gánh thùng trái) | **Cần gen bổ sung:** lấy `seed_06` (hướng bước ngang phải chuẩn profile) làm gốc để dẫn xuất đủ **4–6 khung chu kỳ bước đi** cùng khuôn mặt/áo bà ba/nón lá + tách Alpha + gán `foot_anchor_px` |
| **5. Xe quân sự chạy (`VehicleMotion`)** | `seed_10_vehicle_military-jeep-3q.jpg` | **Cần bổ sung tách bộ phận:** `seed_10` là góc `3/4` bánh dính thân. Cần gen/dẫn xuất xe Jeep góc gần ngang (hoặc chếch nhẹ khớp góc đường `seed_02`) **tách riêng `chassis` (không bánh) + `wheel` đơn để quay thật theo quãng đường** |
| **6. Khói, bụi & Đèn dầu (`20–30s`)** | Khói/đèn trong `seed_05`, `seed_07` | Gen/tạo sprite texture khói trắng/bụi đất `RGBA` hoặc render bằng shader/canvas particle hạt mờ khớp nét mực; tách layer cửa sổ nhà hiên sáng đèn dầu ấm (`seed_07`) |

---

## 3. Ràng buộc chi phí & chuyển giao sang `EPIC-027B`

- Mọi bước sinh ảnh bổ sung phải ghi số lượt gen (generation count), số ảnh đạt/loại vào `assets_manifest.json` để phục vụ đánh giá chi phí ở `EPIC-027E`.
- Kết thúc `EPIC-027B` phải bàn giao đủ file PNG `RGBA` trong `assets/normalized/` + `assets_manifest.json`, tuyệt đối **chưa viết animation** cho tới khi 3 khung ghép tĩnh ở `EPIC-027C` được Owner duyệt.
