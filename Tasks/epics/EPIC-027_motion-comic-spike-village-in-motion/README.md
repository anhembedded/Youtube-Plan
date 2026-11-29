# EPIC-027 — Technical & Artistic Spike: Motion Comic lập trình bằng code (`SPIKE-01 — A Village in Motion`, `AMN-13 VI`)

- **Status:** ✅ Done (`2026-11-29` — hoàn tất 5/5 task `EPIC-027A..E`; đã xuất `SPIKE-01` trên Remotion, chạy đối chứng Godot `v1`/`v2` trên `8–20s`, và chốt [D-175](../../../Docs/Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md))
- **Origin:** Owner (`2026-11-29`) gửi bản đề xuất *Programmable Cinematic Motion Comic* kèm 11 ảnh khởi điểm ([seed assets](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/assets/seed/README.md)) để kiểm chứng hướng làm phim minh họa lịch sử lập trình bằng code cho kênh tiếng Việt `AMN-13 VI — Hồ Sơ Bằng Tranh` (`@HoSoBangTranh`).
- **North star:** [`Channel-vi/Identity-and-Profile.md`](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel-vi/Identity-and-Profile.md), [`Channel-vi/Visual-Style-and-Workflow.md`](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel-vi/Visual-Style-and-Workflow.md), [`tools/vidkit/docs/SPEC.md`](../../../tools/vidkit/docs/SPEC.md) (`VK-91`, `VK-92`) và [`PRO-009`](../../proposal/PRO-009.md) ([D-171](../../../Docs/Decisions/D-171_pro009-remotion-supplementary-motion-engine.md)).
- **Phases:** Charter: written — mục tiêu, 11 tiêu chí nghiệm thu và ranh giới không đẻ thêm Blender/AI video đã khóa từ đề xuất ngày `2026-11-29` · Discover: skipped — kế thừa hạ tầng Remotion + Three.js (`D-171`, `D-174`) và Style Bible *Ligne-Claire* (`D-153`, `EPIC-020`) · De-risk: **bản thân `EPIC-027` là Technical & Artistic Spike 30 giây** (`SPIKE-01`) để trả lời 3 câu hỏi trước khi đầu tư quy mô lớn · Decisions: ghi nhận ở `EPIC-027E` sau khi đo kết quả thực tế (Remotion vs. đối chứng có điều kiện với Godot trên cùng cảnh `8–20s`).
- **Tracking:** [`TRACKING.md`](TRACKING.md)
- **Decisions:** [D-097](../../../Docs/Decisions/D-097_amn13-vietnamese-images-risk-accepted.md), [D-153](../../../Docs/Decisions/D-153_amn13-separate-vietnamese-comic-channel.md), [D-171](../../../Docs/Decisions/D-171_pro009-remotion-supplementary-motion-engine.md), [D-175](../../../Docs/Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md).
- **Dependencies:** [EPIC-020](../EPIC-020_vietnamese-comic-visual-spike/README.md) (Style Bible nền), [EPIC-024](../EPIC-024_vidkit-artifact-ai-matting/README.md) (hỗ trợ tách alpha khi sẵn sàng, không chặn khởi động A–B), [EPIC-025](../EPIC-025_vidkit-preview-profile-and-gpu-pipeline/README.md) (hỗ trợ `--quality preview`).

---

## 1. Decisions already made
1. **Không dựng lại hạ tầng cầu nối `PRO-009`:** Tận dụng thẳng `tools/vidkit/remotion/` (`Remotion 4.0.547` + `Three.js` WebGL + `VK-91` PNG Sequence `RGBA` + `ContentAddressedMotionCache`) đã chạy thật ở [D-171](../../../Docs/Decisions/D-171_pro009-remotion-supplementary-motion-engine.md) và [D-174](../../../Docs/Decisions/D-174_amn8-pro011-asset-pack-remotion-webgl-fx.md). Không dựng thêm hệ thống timeline, theme hoặc quản lý asset thứ hai ngoài `vidkit`.
2. **Remotion là renderer chính ban đầu; Godot chỉ làm đối chứng có điều kiện:** Không tích hợp Godot vào `vidkit` hay thêm Blender/AI Image-to-Video trong Spike này. Nếu Remotion không đạt chất lượng chuyển động nhân vật/ánh sáng, lấy **đúng cảnh `8–20s`**, cùng bộ asset và camera để dựng lại bằng Godot rồi so sánh trực tiếp.
3. **Master Scene First + Cổng Tĩnh trước khi Animation (`EPIC-027C`):** Không gen 10 asset rời rạc từ 10 prompt độc lập và **không viết code animation** trước khi ghép các lớp tĩnh lại thành một khung cảnh trông như cùng một bức tranh được Owner duyệt.
4. **Ranh giới bằng chứng lịch sử (`D-097`, `CH-16`):** `SPIKE-01` (và clip VFX `5s` tùy chọn) chỉ dùng bối cảnh làng quê minh họa tổng hợp để thử kỹ thuật; tuyệt đối **không** gán nhãn thành sự kiện, trận đánh hay hồ sơ lịch sử có thật.

## 2. Goals — measurable
| Metric | Today (2026-11-29) | When the epic is done |
| :--- | :-: | :-: |
| Art Bible `v0.1` & chuẩn asset Motion Comic `16:9` | Đã có Style Bible tranh tĩnh `9:16` (`Channel-vi/Visual-Style-and-Workflow.md`) và `11` ảnh seed | Khóa Art Bible `v0.1` + bảng màu + đặc tả Alpha/neo tọa độ + hợp đồng `vidkit` (`fps`, âm thanh) |
| Bộ asset Animation-Ready (`Master Scene First`) | Mới có nền sạch (`seed_02`), cây (`seed_11`), nhà (`seed_04`), 2 dáng đơn (`seed_06/08`), xe 3/4 (`seed_10`) | Bộ PNG `RGBA` thật (đủ `WalkCycle`, xe tách bánh, tiền cảnh, khói/bụi, bầu trời chiều), ghép tĩnh khớp bức tranh |
| Phim Spike `SPIKE-01 — A Village in Motion` | `0s` | `30 s` (`1920×1080`, `24` hoặc `30 fps` theo hợp đồng `vidkit`), 100% code Remotion + phối âm & xuất qua `vidkit` |
| Số đo ra quyết định framework (`Remotion` vs. `Godot`) | Chưa đo cho Motion Comic nhân vật | Đủ bảng đo 11 tiêu chí (thẩm mỹ, chuyển động, tiếp đất, lượt gen, thời gian, chi phí) + Decision Record `D-nnn` |

## 3. Child tasks, ordered by dependency
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-027A](completed/EPIC-027A_design-art-bible-and-vidkit-contract.md) | Kiểm tra hợp đồng `vidkit` (`PRO-009` / `fps` / audio không thoại), viết `Art Bible v0.1` & khóa đặc tả bộ Asset + cảnh `SPIKE-01` (`Design` · Reasoning: `High`) | None | 🟡 | ✅ Done (2026-11-29) |
| [EPIC-027B](completed/EPIC-027B_generate-and-normalize-spike-assets.md) | Phân tích 11 ảnh seed, hoàn thiện Master Scene + dẫn xuất/chuẩn hóa bộ PNG `RGBA` animation-ready (Python alpha check, `WalkCycle`, xe tách bánh, anchor JSON) (`Execution` · Reasoning: `Medium`) | EPIC-027A | 🔴 | ✅ Done (2026-11-29) |
| [EPIC-027C](completed/EPIC-027C_static-composite-and-owner-gate.md) | Ghép tĩnh 3 khung cảnh mẫu (`0–8s`, `8–20s`, `20–30s`) thành trang kiểm & trình Owner duyệt đồng bộ thị giác trước khi animation (`Review` · Reasoning: `High`) | EPIC-027B | 🟡 | ✅ Done (2026-11-29) |
| [EPIC-027D](completed/EPIC-027D_program-remotion-spike-and-vidkit-render.md) | Lập trình `30s` `SPIKE-01` trong `tools/vidkit/remotion/`, phối `SFX`/`BGM-19` và render xuất phim qua `vidkit` (`Execution` · Reasoning: `High`) | EPIC-027C | 🔴 | ✅ Done (2026-11-29) |
| [EPIC-027E](completed/EPIC-027E_evaluate-spike-and-godot-comparison.md) | Chấm 11 tiêu chí nghiệm thu, dựng đối chứng cảnh `8–20s` bằng Godot (`v1` + `v2` rig 8 mảnh), đo chi phí/giờ & chốt [D-175](../../../Docs/Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md) (`Review` · Reasoning: `High`) | EPIC-027D | 🟡 | ✅ Done (2026-11-29) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| 1. Khóa thiết kế & Tài sản (`A`, `B`, `C`) | `Art Bible v0.1` + hợp đồng `vidkit` rõ; bộ asset PNG có kênh Alpha thật & metadata neo bàn chân; ghép tĩnh `3` khung (`0–8s`, `8–20s`, `20–30s`) được Owner duyệt đồng nhất như 1 bức tranh | `seed/` + `normalized/` PNGs có báo cáo alpha Python; ảnh ghép tĩnh được Owner ký `OK` ở `EPIC-027C` |
| 2. Lập trình, Render & Quyết định (`D`, `E`) | Xuất được `SPIKE-01` `30s` (`1920×1080`) có tiếng đồng bộ bằng lệnh `vidkit` tái lập được; đánh giá đủ 11 tiêu chí + bảng chi phí/lượt gen; chốt hướng framework qua Decision Record | File `.mp4` + mã nguồn trong `tools/vidkit/remotion/` + manifest + `Decision Record` tại `Docs/Decisions/` |

## 5. Out of scope
- Sản xuất video hoàn chỉnh dài 8–12 phút hay mở rộng thư mục thư viện animation tổng quát trước khi Spike chứng minh khả thi.
- Cài đặt Blender, AI Image-to-Video, hay ghép Godot thành dependency bắt buộc trong `vidkit`.
- Chỉnh sửa quy chuẩn quy trình 8 tầng hiện hữu hoặc giả mạo tư liệu lịch sử thật (`D-097`).

## Notes (newest first)
- **2026-11-29** — Khởi tạo `EPIC-027` theo yêu cầu Owner và lưu toàn bộ 11 ảnh seed vào `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Research/Spike-01_Village-in-Motion/assets/seed/`; mở sẵn `EPIC-027A` ở trạng thái `Ready`.
