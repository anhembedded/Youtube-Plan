# D-207 — `vidkit` & `AMN-15`: Mở `EPIC-040` xây dựng mô-đun chuyên môn `vidkit.comic` thuần Python (chia theo cơ chế thị giác) kết hợp Gói Nhân vật độc lập (`Character Bundles`)

**Scope:** [EPIC-040](../../Tasks/epics/EPIC-040_vidkit-comic-module-and-character-bundles/README.md), `tools/vidkit/`, [AMN-15](../Niches/AMN-15_English-Learning-System/Niche.md), [EPIC-038](../../Tasks/epics/EPIC-038_derisk-english-learning-system/README.md) (`EPIC-038E`)
**Date:** 2026-12-03
**Status:** Accepted
**Decided by:** The owner: *"ok, tao epic đi ní"* (`PA-1`, chat 2026-12-03, [SRC-550](../README.md#7-source-register)) $\rightarrow$ cập nhật sang **Phương án A (`Master-Frame-First + Layer Decomposition`)**: *"Đây mới đúng là thứ chúng ta cần. các master frame, sau đó tách layer hình để tạo animation nhẹ, chứ ko có dùng từ asset riêng lẽ, nó sẽ ko ăn nhập vs nhau"* $\rightarrow$ *"Phương án A"* ([SRC-551](../README.md#7-source-register)).
**Supersedes / updates:** Chốt hướng thực thi kỹ thuật cho [Spike `S-2`](../Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md) và `EPIC-038E` (thay vì phụ thuộc `Remotion VK-91` trên máy chưa cài `Node.js`, xây dựng lát cắt mỏng của mô-đun `vidkit.comic` thuần Python); giữ nguyên quy tắc không hằng số kênh trong mã lõi của [D-076](../README.md).
**Answers:** Câu hỏi kiến trúc của owner tại `Docs/README.md §1a` (`2026-12-03`, `PA-1` vs `PA-2` vs `PA-3`).

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích ([SRC-550](../README.md#7-source-register)) |
| ✅ Fact | đo/kiểm trực tiếp trên máy làm việc Windows (`Pillow 13.0.0`, `OpenCV 5.1.0`, `FFmpeg 9.0.2` có sẵn; `Node.js` chưa cài) và đối chiếu [SAD.md](../../tools/vidkit/docs/SAD.md) |

---

## 1. Context
Sau khi duyệt [D-206](D-206_amn15-cvls-and-15s-remotion-spike.md), owner cho phép mở riêng một mô-đun chuyên môn hỗ trợ hoạt họa truyện tranh (`"animate truyện"`) trong `vidkit` và hỏi ý kiến về việc chia nhiều sub-module theo từng nhân vật ([SRC-549](../README.md#7-source-register)).

Kiểm tra thực địa kho mã `tools/vidkit/` và môi trường máy Windows hiện tại cho thấy:
1. **Môi trường & hiệu năng:** Máy hiện tại đã có `Pillow 13.0.0`, `OpenCV 5.1.0` và `FFmpeg 9.0.2`, nhưng chưa cài `Node.js` (nên `Remotion VK-91` chưa chạy cục bộ ngay và vốn tốn `222 ms/khung` ở [D-175](D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md)). Các phép dựng khung truyện đa giác, *Panel Breaking*, bong bóng thoại, đường tốc độ hướng tâm và quy đổi chiều cao `cm` trên mặt đất chung đều là hình học 2D phẳng — vẽ trực tiếp trong Python nhanh hơn nhiều và tương thích tự nhiên với `GroupLayer` (`VK-142`), `ComposedMotion` (`VK-141`), `video-frame --info` ([D-191](D-191_vidkit-fast-inspection.md)) và bộ đệm cảnh ([D-205](D-205_vidkit-scene-cache-syntax-infra.md)).
2. **Ranh giới giữa Cơ chế và Nhân vật (`D-076`, `SAD §4`):** Khác biệt giữa `Gemma`, `Cap`, `Rio`, `Leo`, `Archer`, `Libby` nằm ở dữ liệu giải phẫu (`160–187 cm`, `7.25–7.75` đầu, `AMN15_Character_Canon_v1.json`) và tổ hợp hiệu ứng chữ ký, không phải thuật toán vẽ khác nhau. Nếu tách sub-module **mã Python** theo từng nhân vật (`gemma.py`, `cap.py`...), mỗi lần thêm khách mời (`Sage CHR-07`) hoặc tái sử dụng cho `AMN-13 VI` (*Hồ Sơ Bằng Tranh*) sẽ phải sửa mã nguồn `vidkit`, lặp lại `4` tầng kiểm thử và vi phạm quy tắc `1` cấp thư mục lẫn `test_no_hard_assumptions.py`.

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| **`PA-1` (Đã chọn).** `1` mô-đun mã `vidkit.comic` thuần Python (chia `impl/` theo cơ chế: `panels, actor, speech, fx`) + `N` Gói Nhân vật độc lập (`Channel/characters/<id>/`) ở tầng dữ liệu ngách; triển khai `2` đợt (Đợt 1 tối thiểu cho `Spike S-2`, Đợt 2 sau khi nghiệm thu `S-2`) | Quản lý từng nhân vật theo thư mục riêng đúng ý owner; thêm nhân vật mới tốn `0` dòng mã Python; dùng chung cho cả `AMN-15` và `AMN-13 VI`; chạy ngay trên máy Windows không cần `Node.js` | Cần thiết kế hợp đồng `vidkit.comic` + kiểm độc lập theo `D-070` (`EPIC-040A..F`) | Owner, 2026-12-03 ([SRC-550](../README.md#7-source-register)); `SAD §4`, `D-076` |
| **`PA-2`.** Tách sub-module mã Python riêng cho từng nhân vật (`comic/gemma`, `comic/cap`...) | Tên nhân vật hiện trực tiếp thành tên file Python | Lặp mã nặng, vi phạm *Open/Closed* (`VK-14`), đụng quy tắc `1` cấp thư mục & không hằng số kênh, khóa cứng hiệu ứng giữa các nhân vật | Bị loại qua phân tích kiến trúc |
| **`PA-3`.** Không tạo mô-đun Python `vidkit.comic`, chỉ viết trong `Remotion VK-91` | Tận dụng CSS/SVG trình duyệt | Buộc cài `Node.js`/Chromium cục bộ, tốc độ `222 ms/khung` chậm hơn khi dựng tập dài, không tích hợp trực tiếp đồ thị `Layer` Python | [D-175](D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md) |

## 3. Decision
🟢 Phê duyệt **`PA-1` (nâng cấp sang Phương án A — Master-Frame-First & Layer Decomposition)** và mở **[EPIC-040](../../Tasks/epics/EPIC-040_vidkit-comic-module-and-character-bundles/README.md)**:
1. **Kiến trúc Mô-đun `vidkit.comic` (`tools/vidkit/vidkit/comic/`):**
   - Tuân thủ đầy đủ cấu trúc `contracts/`, `models/`, `impl/` (`≤ 400` dòng/tệp, `≤ 40` dòng/hàm, không thêm thư viện bên thứ ba mới ngoài `Pillow` mặc định và `OpenCV` tùy chọn có đường lùi CPU theo [D-116](D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md)).
   - Trong `impl/`, phân nhóm theo **cơ chế thị giác Master-Frame-First**: `panels` (cắt ô đa giác, *Diagonal Split*, *Inset Panel*, *Panel Breaking*, di chuyển camera nhẹ trên `MasterFrame`), `layers` (tách lớp tiền cảnh/ô phụ/bong bóng từ chính `MasterFrame` kèm mặt nạ & bù nền mờ, tạo chuyển động `2.5D` nhẹ đồng bộ thay vì ghép sprite nhân vật rời trên nền trống), `speech` (bong bóng thoại pop-in đồng bộ với track thoại thật + chữ tượng thanh `SFX`), và `fx` (*Manpu* gắn theo tọa độ đầu `U`, *Speed Lines*, *Impact Frame*, *Color Shift*, hiệu ứng chữ ký gọi theo tên).
   - Bổ sung quy tắc kiểm tự động ở `qa` (*Split-Attention Guard*) cảnh báo khi hiệu ứng chấn động/chữ `SFX` nổ đè lên khoảng thời gian phát câu thoại mục tiêu (`A38`, `R-44`) hoặc thiếu khoảng lặng *deadpan* (`CH-6`).
2. **Kiến trúc Gói Nhân vật Độc lập (`Docs/Niches/<niche>/Channel/characters/<id>/`):**
   - Mỗi nhân vật sở hữu `1` thư mục dữ liệu và preset riêng (`profile.json` nối từ `AMN15_Character_Canon_v1.json`, `signature_fx.json`, `voice.json`, `ref_plates/` làm ảnh tham chiếu giữ nhận diện khi sinh `MasterFrame`), cho phép chuẩn hóa prompt và ghi đè hiệu ứng linh hoạt theo từng cảnh mà không ép ghép sprite nhân vật rời. Cổng đọc `CharacterBundleSource` đặt ở `comic`, bộ đọc đĩa `FileCharacterBundleSource` đặt ở `assets/`, nối dây tại `project`.
3. **Lộ trình `2` đợt gắn chặt với cổng kiểm chứng `Spike S-2` (`EPIC-038`):**
   - **Đợt 1 (`EPIC-040A..F`):** Thiết kế, rà độc lập, cài đặt tập con tối thiểu (`Minimum Viable CVLS` trên `4` Master Frames `S-2`) cùng `2` gói `characters/gemma/` và `characters/cap/` để phục vụ trực tiếp việc dựng video `15–20s` ở `EPIC-038E`.
   - **Đợt 2 (`EPIC-040G`, giữ `Draft`):** Chỉ mở rộng nốt `4` gói nhân vật (`rio, leo, archer, libby`) và các mẫu hiệu ứng nâng cao sau khi owner xem bản dựng `S-2` và xác nhận số giờ `KPI-7` khả thi trong trần `C3`.

## 4. Post-decision re-evaluation (`Clarify`, `Approach §7`, `Assumptions`)
- **Clarify (`C2`, `C3`, `C7`, `O2`, `AC3`):** Không thêm gói trả phí hay thư viện ngoài mới (`C2`, `C7` giữ nguyên); giảm mạnh thời gian chờ render trên máy Windows và khóa phạm vi Đợt 1 vào đúng nhu cầu của `Spike S-2` để bảo vệ `C3 = 35 giờ/tuần` (`R-42`, `A43`).
- **Vocabulary (`Docs/VOCABULARY/README.md §4`):** Bổ sung hai thuật ngữ chính thức **Mô-đun truyện tranh (`vidkit.comic`)** và **Gói nhân vật (`Character Bundle`)**.
