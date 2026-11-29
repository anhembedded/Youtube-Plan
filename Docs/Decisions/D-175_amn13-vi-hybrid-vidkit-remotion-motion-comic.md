# D-175 — Chọn mô hình Hybrid `vidkit` + Remotion (`VK-91`) làm quy trình chính cho `AMN-13 VI`, chưa tích hợp Godot vào lõi `vidkit` (`OPT-A`)

**Scope:** [EPIC-027](../../Tasks/epics/EPIC-027_motion-comic-spike-village-in-motion/README.md) (`AMN-13 VI — Hồ Sơ Bằng Tranh`)
**Date:** 2026-11-29
**Status:** Accepted
**Decided by:** The owner (*"Vậy làm OPT-A thui, OPT-C nó rủi ro quá"* — "Take OPT-A only, OPT-C is too risky", chat 2026-11-29, [SRC-519](../README.md#7-source-register))
**Supersedes / superseded by:** Kế thừa [D-171](D-171_pro009-remotion-supplementary-motion-engine.md) (`PRO-009` cầu nối Remotion) và [D-153](D-153_amn13-separate-vietnamese-comic-channel.md) (`AMN-13 VI`)

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | Xác minh trực tiếp từ `SPIKE-01` (`VP-901_vi`, `godot_bench/`, `04_SPIKE_EVALUATION.md`, `05_GODOT_COMPARISON_8_20S.md`, ngày `2026-11-29`) |
| 🟢 Owner decision | *"Vậy làm OPT-A thui, OPT-C nó rủi ro quá"* — chọn `OPT-A` / `OPT-1` Hybrid `vidkit` + Remotion, loại trừ `OPT-C` |

## 1. Context

Sau khi dựng hoàn chỉnh `SPIKE-01 — A Village in Motion` (`30.00 s`, `1920×1080`, `24 fps`) bằng Remotion qua cầu nối `VK-91` của `vidkit` (`EPIC-027D`), và chạy nhánh đối chứng 1-1 `SC-2` (`8–20s`, `12.00 s` / `288` khung) trên **Godot `4.7.2`** với cả hai bộ rig (`v1` cắt từ `VA-11` vs. `v2` *Modular Bleed Rig* 8 mảnh có phần bù khớp ở vai/cổ/hông/gối):
- **Remotion + `vidkit` (`VP-901_vi`):** Tự động 100%, `162.32 s` cho `30.00 s` (`222 ms/khung`), giữ nguyên 100% nét mực/nếp áo vẽ tay gốc, vượt `video-review` (`AU-1 = -14.0 LUFS`, `0` lỗi) không sửa một dòng code Python lõi nào của `vidkit`.
- **Godot `4.7.2` (`godot_bench/`):** Xuất `.avi` MJPEG chỉ mất `23.89–24.94 s` cho `12.0 s` (`GPU 3.49–4.36 ms/khung`), nhưng `--write-movie *.png` nghẽn `284.05 s` (`922.6 ms/khung`). Để `Skeleton2D` không bị rách nếp áo ngực như `v1`, khâu chuẩn bị asset bắt buộc phải gen & tách bảng mảnh có phần bù khớp (`gen_02` 8 mảnh), làm công chuẩn bị tăng `~3×` so với thả 4–8 frame sprite rời vào Remotion.
- **Tranh tĩnh thuần + pan/zoom (`OPT-C`):** Chủ kênh đánh giá quá rủi ro về sức giữ chân và tính nhất quán thị giác cho *Hồ Sơ Bằng Tranh*.

## 2. Options

| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| **`OPT-A`** (Hybrid `vidkit` + Remotion chọn lọc, chưa gắn Godot vào lõi `vidkit`) | Tận dụng 100% cầu nối `VK-91` đã kiểm chứng; không gánh thêm engine/GDScript; giữ tốc độ dựng bền vững trong ngân sách `C3` | Nhân vật dùng *limited animation* (`4–8` dáng) ở toàn/trung cảnh thay vì xương `Skeleton2D` mượt `24 fps`; với cảnh nào thật sự cần diễn cận có thể gọi ngoài qua `FX-17` | `04_SPIKE_EVALUATION.md`, `05_GODOT_COMPARISON_8_20S.md` (`2026-11-29`) |
| **`OPT-B` / `OPT-2`** (Chuyển ngay cảnh nhân vật/ánh sáng sang Godot `.avi` → `FX-17`) | Chuyển động `Skeleton2D` `24 fps` mượt, sạch khớp nếu có bộ 8 mảnh bleed (`Godot v2`), xuất `.avi` nhanh (`~2.1×`) | Tăng công chuẩn bị mảnh có phần bù khớp `~3×` cho mỗi nhân vật; thêm phụ thuộc Godot 4 + script GDScript riêng từng cảnh | `05_GODOT_COMPARISON_8_20S.md` §1 & §4 (`compare_3way_*.png`) |
| **`OPT-C`** (Quay về tranh tĩnh *Ligne-Claire* + pan/zoom nhẹ) | Tốn ít asset nhất | Rủi ro cao về chiều sâu thị giác & giữ chân người xem (*"OPT-C nó rủi ro quá"*) | Rejected by owner (`SRC-519`) |

## 3. Decision

Chấp thuận **`OPT-A`** (`OPT-1`):
1. **`AMN-13 VI — Hồ Sơ Bằng Tranh` chốt kiến trúc Hybrid `vidkit` + Remotion (`VK-91`):**
   - Các phân đoạn giải thích tài liệu, trích chứng cứ, Polaroid và sơ đồ/bản đồ dùng bộ hiệu ứng gốc tốc độ cao của `vidkit` (`FX-01/02/08/19/24..29`).
   - Các nhịp kể chuyện minh họa chuyển động (*hero motion beats*, ~`30–90 s/tập`) dùng Remotion qua `VK-91` theo quy trình *Master Scene First — Asset Derivation* ([02_ART_BIBLE_V01.md](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/02_ART_BIBLE_V01.md)).
2. **Không tích hợp Godot vào lõi `vidkit` ở giai đoạn Pilot v1:** Mọi thử nghiệm trong `godot_bench/` được lưu làm tài liệu đối chứng kỹ thuật (*reference benchmark*). Nếu về sau có cảnh bắt buộc diễn xuất nhân vật cận phức tạp, mới kích hoạt dựng clip lẻ ngoài qua `FX-17` kèm bộ asset tách khớp có phần bù.

## 4. Consequences

- Đóng hoàn chỉnh [EPIC-027E](../../Tasks/epics/EPIC-027_motion-comic-spike-village-in-motion/completed/EPIC-027E_evaluate-spike-and-godot-comparison.md) và toàn bộ epic [EPIC-027](../../Tasks/epics/EPIC-027_motion-comic-spike-village-in-motion/README.md).
- Khi sản xuất tập pilot chính thức của `AMN-13 VI`, storyboard (`Tầng 6`) phải giới hạn số cảnh dùng Remotion full-screen ở mức chọn lọc (`3–6` nhịp/tập) để tổng thời gian render giữ trong quỹ `C3`, đồng thời chuẩn bị tối thiểu `6–8` dáng cho `WalkCycle` nếu đi bộ ở trung cảnh để giảm cảm giác giật nhịp `205 ms`.
