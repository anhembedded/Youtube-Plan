# 02 — Art Bible `v0.1` & Quy Chuẩn Metadata Asset cho `SPIKE-01`

- **Phạm vi:** Tài liệu chuẩn mỹ thuật và kỹ thuật đầu vào cho **Programmable Cinematic Motion Comic** trên nhánh `AMN-13 VI — Hồ Sơ Bằng Tranh` (`@HoSoBangTranh`), mở rộng trực tiếp từ [`Channel-vi/Visual-Style-and-Workflow.md`](../../Channel-vi/Visual-Style-and-Workflow.md) (`D-153`) sang khổ `16:9` động (`1920×1080`, `24 fps`).
- **Ràng buộc lịch sử (`D-097`, `CH-16`):** Cảnh thử nghiệm làng quê là **minh họa tổng hợp cho mục tiêu kỹ thuật**, không gán nhãn sự kiện lịch sử cụ thể. Khi áp dụng vào tập thật về sau, tài liệu thật vẫn ghim bằng thẻ Polaroid theo mô hình Hybrid 3 lớp.

---

## 1. Quy chuẩn phong cách hội họa (`Ligne-Claire Historical Graphic Novel`)

| Thuộc tính | Chuẩn áp dụng cho `SPIKE-01` | Cách kiểm soát |
| :--- | :--- | :--- |
| **Art style & Nét vẽ** | Historical Graphic Novel *Ligne-Claire* kết hợp nét mực chi tiết (nét đen nâu đồng đều, không sketch mờ nhạt) | Lấy [seed_01](assets/seed/seed_01_style-board_strategic-hamlet.jpg) & [seed_03](assets/seed/seed_03_master_paddy-jeep-buffalo-farmer.jpg) làm ảnh neo phong cách (style anchor) khi gen dẫn xuất |
| **Giải phẫu & Tỷ lệ** | Tỷ lệ người trưởng thành tự nhiên (`~7–7.5` đầu), không chibi, không cường điệu anime | Kiểm đối chiếu khi ghép tĩnh cạnh xe Jeep, nhà sàn và hàng rào tre ở `EPIC-027C` |
| **Đổ bóng & Chất liệu** | Cel-shading 2 sắc độ minh họa + kết cấu giấy và màu nước nhẹ; **không photorealistic 3D** | Không dùng đèn neon, không áp blur bóng giả kiểu cắt dán |
| **Phối cảnh & Ánh sáng** | Cùng hướng nguồn sáng trong một cảnh (đoạn `0–20s`: nắng xiên chiều từ trái/sau; đoạn `20–30s`: ánh chiều lạnh + đốm sáng đèn dầu ấm) | Dùng cùng Master Scene và lớp `ColorGrade` + `DynamicLighting` trong code |

---

## 2. Bảng màu cơ sở & Biến thể theo phân đoạn

| Vai trò màu | Mã Hex | Ứng dụng chính trong `SPIKE-01` |
| :--- | :--- | :--- |
| **Ink Black** | `#252820` | Nét viền nhân vật/vật thể, bóng tối sâu dưới mái hiên & tán cây |
| **Military Olive** | `#606747` | Thân xe quân sự, tán lá rậm, bụi cỏ xanh rêu |
| **Warm Paper** | `#d7c29c` | Mảng nắng nền trời chiều, đất cát sáng, ánh sáng ấm |
| **Earth Brown** | `#967351` | Đường đất, vách tre, gỗ nhà sàn, thân cây dừa |
| **Muted Sky** | `#69838a` | Nền trời dịu, mặt nước ruộng/kênh, bóng xa mờ parallax |
| **Brick Red** | `#a35740` | Mái ngói cổng đình, chi tiết điểm ấm, ánh hắt đèn dầu chiều tối |

- **Biến thể sáng `20–30s` (Chuyển chiều tối):** Giảm độ sáng tổng thể xuống nền xanh xám chiều (`#2b333a` / `#69838a` hạ sáng), đồng thời bật quầng sáng đèn dầu ấm (`#f0b35e` → `#a35740`) rọi từ trong hiên nhà tranh (`seed_07`).

---

## 3. Quy trình bắt buộc: **Master Scene First — Asset Derivation**

1. **Không gen rời từng prompt độc lập.** Mọi asset bổ sung ở `EPIC-027B` (chuỗi bước đi, xe tách bánh, tiền cảnh che khuất, khói/bụi) bắt buộc truyền ảnh Master Scene (`seed_03` / `seed_07`) và ảnh nhân vật/xe gốc (`seed_06` / `seed_08` / `seed_10`) làm ảnh tham chiếu đầu vào.
2. **Tất cả file động phải có kênh Alpha thật (`RGBA`):** Nghiêm cấm dùng ảnh nền trắng/kem đục (`RGB`). Mỗi tệp PNG sau chuẩn hóa Python phải vượt kiểm tra:
   - `mode == "RGBA"`
   - Tồn tại vùng trong suốt thật (`min_alpha == 0`) và không sót viền trắng/halo quanh đường mực `#252820`.
3. **Khóa neo bàn chân & tâm xoay (`assets_manifest.json`):**

```json
{
  "asset_id": "char_woman_walk_f01",
  "file": "normalized/char_woman_walk_f01.png",
  "role": "character_walk_frame",
  "width": 512,
  "height": 768,
  "alpha_verified": true,
  "alpha_coverage": 0.41,
  "foot_anchor_px": [254, 732],
  "foot_anchor_norm": [0.4961, 0.9531],
  "scale_ref_height_px": 175
}
```

- Với **WalkCycle (`SpriteActor`)**: tọa độ `foot_anchor_px` phải ghim thẳng hàng lên mặt đường của cảnh và tốc độ tịnh tiến ngang phải khớp khoảng sải chân mỗi chu kỳ bước để **không trượt chân**.
- Với **Vehicle (`VehicleMotion`)**: tách tối thiểu `chassis.png` và `wheel.png` có `wheel_pivot_px` ở chính tâm trục bánh để code quay bánh đúng vận tốc `v = omega * R`.
- Với **Vegetation (`WindMotion`)**: phân vùng gốc (`root_anchor_norm`) đứng yên, chỉ lắc nhẹ đỉnh tán lá quanh trục gốc.
