# 05 — Đối Chứng Thực Nghiệm 1-1: Remotion vs. Godot `4.7.2` trên Cảnh `SC-2` (`8–20s`)

- **Thuộc task:** [EPIC-027E](../../../../../Tasks/epics/EPIC-027_motion-comic-spike-village-in-motion/completed/EPIC-027E_evaluate-spike-and-godot-comparison.md) (`✅ Done` — đối chứng `OPT-B` & chốt **`OPT-1` / `OPT-A`** tại [D-175](../../../../Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md))
- **Độ dài đối chứng:** Đúng phân đoạn `SC-2` (`8.0s → 20.0s`, `12.00 s` = `288 khung` @ `1920×1080`, `24 fps`) dùng cùng bộ ảnh nền/xe/cây/tiền cảnh (`VA-01..14`) và cùng công thức quỹ đạo camera/xe/gió.
- **Vật phẩm đối chứng:**
  - Clip Godot cục bộ (git-ignored trong `godot_bench/build/`): `godot_sc2_8_20s.mp4` (`13.40 MiB`) · Mã nguồn Godot: [`godot_bench/Main.gd`](godot_bench/Main.gd) & [`build_godot_rig_parts.py`](godot_bench/scripts/build_godot_rig_parts.py)
  - 3 tấm đối chiếu `1:1` (`Remotion` trái vs. `Godot 4.7.2` phải): [ab_10s.png](out/comparison/ab_10s.png), [ab_14s.png](out/comparison/ab_14s.png), [ab_18s.png](out/comparison/ab_18s.png).

---

## 1. Bảng so sánh số đo thực tế (`SC-2`: `12.0 s` / `288` khung `1080p @ 24 fps`)

| Chỉ số đo | Remotion (`VP-901_vi`, `VK-91`) | Godot `4.7.2` (`--write-movie *.png`) | Godot `4.7.2` (`--write-movie *.avi` MJPEG) |
| :--- | :--- | :--- | :--- |
| **Kỹ thuật nhân vật** | 4 sprite nguyên bản `VA-11..14` chuyển nhịp `~205 ms` (*limited animation*) | **`Skeleton2D` + 7 `Bone2D`** tách 6 mảnh từ `VA-11`, nội suy `24 fps` liên tục | Như cột PNG (`24 fps` liên tục) |
| **Ánh sáng & Hạt** | CSS `filter` + sprite khói/bụi loop hàm sin | `GPUParticles2D` khói/bụi + `PointLight2D` + `CanvasModulate` | Như cột PNG |
| **Thời gian render cảnh (`288` khung)** | `~64.0 s` nội suy từ tốc độ thực đo `222 ms/khung` (`159.7 s` / `720` khung) | CPU `0.15 s` (`0.51 ms/f`) + GPU `1.03 s` (`3.56 ms/f`) = **`1.18 s` render**, nhưng nén PNG tốn `265.71 s` → **Tổng `284.05 s`** | CPU `0.11 s` + GPU `1.26 s` + mã hóa AVI `8.29 s` → **Tổng `24.94 s`** (`2.08×` real-time, `118.87 MiB`) |
| **So hệ số tốc độ** | **`~5.4×` thời lượng** (`VP-901` cần `0` bước chuyển mã thêm) | **`23.7×` thời lượng** (nghẽn đơn luồng zlib PNG `922.6 ms/khung`) | **`~2.1×` thời lượng** (+ `~2–3 s` `ffmpeg` ra `.mp4` `footage-clip`, nhanh hơn Remotion **`~2.5×`**) |
| **Độ sạch mỹ thuật `1:1` soi trên ảnh** | **Giữ nguyên 100% nét mực & nếp áo gốc** của từng tư thế vẽ (`ab_14s` trái) | Có **vết hở cắt ghép ở nếp áo ngực** khi xoay cánh tay tách từ 1 ảnh tĩnh (`ab_14s` phải); hạt bụi `GPUParticles2D` dễ chụm trắng nếu alpha cộng dồn cao | Như cột PNG |
| **Độ mượt chuyển động `24 fps`** | Chuyển bậc 4 nhịp/chu kỳ, có cảm giác đứng tư thế giữa bước ở `18s` | **Chân tay & giỏ đung đưa mượt liên tục mọi khung hình** | Như cột PNG |

---

## 2. Hai phát hiện kỹ thuật quan trọng từ thử nghiệm thật

1. **Nghẽn thực sự của Godot CLI không nằm ở GPU mà nằm ở định dạng xuất:**
   - Khi chạy `--write-movie sc2_.png` để xuất PNG sequence vào `vidkit`, Godot tốn `922.6 ms/khung` chỉ để nén PNG trên CPU (`284.05 s` cho `12 s` — **chậm hơn Remotion `4.4×`**).
   - Ngược lại, dùng `--write-movie sc2_mjpeg.avi` chỉ mất **`24.94 s`** cho `12 s` (**nhanh hơn Remotion `~2.5×`**), sau đó ném thẳng `.avi` qua `ffmpeg` để nạp vào `footage-clip` của `vidkit` mất chưa tới `3 giây`.
2. **Cắt 1 bức tranh hoàn chỉnh thành mảnh `Skeleton2D` không thay được công vẽ mảnh có phần bù (bleed):**
   - Trong `ab_14s.png`, khi cắt thẳng `VA-11` thành `6` mảnh `Polygon/Sprite` và xoay quanh `Bone2D`, cánh tay vung qua khỏi góc nghỉ làm lộ viền cắt trên thân áo. Nếu dùng Godot `Skeleton2D` cho nhân vật chính ở sản xuất thật, **bắt buộc** ở bước tạo asset phải vẽ riêng từng bộ phận có phần vải/da chườm dư dưới khớp (như rig Live2D/Spine), nếu không tranh *Ligne-Claire* nhìn gần sẽ bị rách khớp.

---

## 3. Ba lựa chọn chốt Decision Record (`D-nnn`) sau khi có cả 2 kết quả

| Lựa chọn | Nội dung | Phù hợp khi |
| :--- | :--- | :--- |
| **`OPT-1` (Khuyến nghị)** | **Phân tầng thực dụng — Remotion làm mặc định `AMN-13 VI` v1; giữ `godot_bench` (`.avi` → `footage-clip`) làm engine dự phòng có điều kiện.** Cảnh toàn/trung, parallax, cây/khói, xe, bóng đèn dùng Remotion (`VK-91`); chỉ gọi Godot `Skeleton2D` cho phân cảnh nào **bắt buộc nhân vật diễn cử động cận kéo dài** (khi đó đầu tư vẽ/tách khớp có phần bù riêng). Chưa tích hợp Godot vào lõi Python `vidkit`. | Muốn làm ngay Pilot thật của `Hồ Sơ Bằng Tranh` với chi phí làm asset thấp, giữ 100% nét vẽ nguyên bản và không tăng gánh bảo trì hệ thống |
| **`OPT-2`** | **Dùng Godot `--write-movie *.avi` → `footage-clip` ngay cho mọi cảnh có nhân vật/ánh sáng động ở Pilot `AMN-13 VI`**, còn Remotion chỉ dùng cho đồ họa vector/bản đồ/thẻ chữ. | Bạn chấm nặng tiêu chí mượt `24 fps` của `Skeleton2D` + `PointLight2D` và chấp nhận thêm bước vẽ bù phần khớp tay/áo trước khi dựng |
| **`OPT-3`** | **Bỏ hoàn toàn đường `Skeleton2D`, quay lại *Limited Animation* + tranh tĩnh *Ligne-Claire* nâng cao** (`6–8` dáng sprite hoặc camera/pan + VFX nhẹ trên `vidkit`). | Bạn thấy độ phức tạp tách mảnh khớp & quản lý 2 engine vượt quá ngân sách `C3` |

---

## 4. Kết quả thí nghiệm kiểm chứng bộ Asset có phần bù khớp (`Godot v2`, `Modular Bleed Rig`)

Theo yêu cầu của Owner (*kiểm chứng xem khi đầu tư đúng bộ asset có phần bù khớp ở vai/cổ/hông/gối thì `Skeleton2D` có hết hẳn vết rách và tốn bao nhiêu công chuẩn bị*):

1. **Cách tạo & chuẩn hóa bộ asset mới:**
   - Sinh `1` bảng sprite rig 8 mảnh tách rời trên nền trắng từ tham chiếu `VA-11` ([gen_02_woman_skeleton2d_sheet.jpg](assets/seed/gen_02_woman_skeleton2d_sheet.jpg)): `head` (cổ tròn), `torso` (áo bà ba nguyên vẹn không dính tay + hông tròn), `arm_basket`, `arm_front`, `thigh_back`, `thigh_front`, `shin_back`, `shin_front` (có mũ gối tròn và dép nguyên vẹn).
   - Chạy script [build_modular_rig_from_sheet.py](godot_bench/scripts/build_modular_rig_from_sheet.py): tách thành phần liên thông lớn nhất, đục lỗ trắng kín trong quai giỏ (`clear_basket_handle_hole`), làm dịu viền mực ngang trên chóp khớp tròn (`soften_interior_cap_ink`) và nối chuỗi xương gối/vai (`Hip -> Thigh -> Shin`, `Torso -> Shoulder/Head`) trong [Main.gd](godot_bench/Main.gd).
2. **Kết quả đối chiếu 3 chiều `1:1` ([compare_3way_10s.png](out/comparison/compare_3way_10s.png), [compare_3way_14s.png](out/comparison/compare_3way_14s.png), [compare_3way_18s.png](out/comparison/compare_3way_18s.png)) & clip cục bộ `godot_v2_sc2_8_20s.mp4` (`26.46 MiB`):**
   - **Sạch 100% vết rách áo ngực & khớp:** Khác với `Godot v1` (cắt trực tiếp `VA-11`, hở ngực rõ ở `14s`), bản `Godot v2` liền lạc hoàn toàn qua mọi góc vung tay/bước gối ở `10s`, `14s`, `18s`.
   - **Bụi đường & gập gối tự nhiên:** Đầu gối co thật khi nhấc chân (`10s`, `18s`), khói/bụi `GPUParticles2D` dịu tiệp màu đường đất (`23.89 s` tổng render `.avi`, GPU `3.49 ms/khung`).
   - **Chi phí thực tế đo được:** Tốn thêm `+1` lượt gen bảng rig rời + công viết & cân 8 tọa độ pivot/bleed khớp (~gấp `~3×` công chuẩn bị asset so với thả 4 frame rời vào Remotion). Điều này xác nhận hoàn toàn nhận định cho mô hình **`OPT-1`**: dùng `Skeleton2D` trên Godot **rất đẹp khi đã chuẩn bị đúng bộ mảnh có phần bù**, nhưng nên dành cho nhân vật/cảnh điểm nhấn thay vì làm rig 8 mảnh cho mọi diễn viên phụ.
