# EPIC-025 — Hồ sơ `--quality preview` (`480p @ 10 fps`), tối ưu GPU/RAM và các nâng cấp `vidkit` từ `VP-022_en`

- **Status:** ✅ Complete (2026-11-29) — owner chấp nhận các điểm còn mở ([SRC-520](../../../Docs/README.md#7-source-register))
- **Origin:** Owner (`2026-11-29`) nâng thẳng ý tưởng `PRO-013` (*"Vạy ko pahri final thì chỉ cần chất lượng 10 frame/s và 480p là được"*, *"PRO-012 , PRO-013 nên là epic luôn ko cần proposal"*) và yêu cầu rà toàn bộ nâng cấp `vidkit` rút ra khi dựng video dài `VP-022_en` (`14.702` khung hình, `1.737 s` render, RAM chạm `96%`).
- **North star:** [`tools/vidkit/docs/SPEC.md`](../../../tools/vidkit/docs/SPEC.md) (`VK-32`, `VK-91`, và các mã `VK-94..97` sẽ khóa ở `EPIC-025A`), [`tools/vidkit/docs/SAD.md`](../../../tools/vidkit/docs/SAD.md) và quy tắc mã [vidkit-code-rules](../../../.agents/rules/vidkit-code-rules.md).
- **Phases:** Charter: skipped — phạm vi `480p @ 10 fps` + tối ưu GPU/RAM + vá điểm nghẽn `VP-022_en` đã được Owner chốt trực tiếp ngày `2026-11-29` · Discover: skipped — các điểm nghẽn đã đo thực nghiệm trên `VP-022_en` (`116 ms/khung`, RAM `94–96%`, benchmark RTX 3060 `gl=angle` nhanh hơn `gl=null` ~`23.2%`, bỏ sót va chạm nhãn `stop_*` của `HistoricalMap` trên `SC-21`) · De-risk: thực thi benchmark A/B ở `EPIC-025A/C` · Decisions: khóa đặc tả `VK-94..97` trong `EPIC-025A`.
- **Tracking:** [`TRACKING.md`](TRACKING.md)
- **Decisions:** [D-146](../../../Docs/Decisions/D-146_vidkit-reference-sampler-opencv-cubic.md), [D-171](../../../Docs/Decisions/D-171_pro009-remotion-supplementary-motion-engine.md), [D-174](../../../Docs/Decisions/D-174_amn8-pro011-asset-pack-remotion-webgl-fx.md); quyết định thiết kế mới khóa trong `EPIC-025A`.
- **Dependencies:** [EPIC-009](../EPIC-009_vidkit-video-toolkit/README.md), [EPIC-021](../EPIC-021_vidkit-ep2-retrospective-and-motion-pipeline/README.md), [D-069](../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md).

---

## 1. Decisions already made
1. Bổ sung hồ sơ `--quality preview` (`480p @ 10 fps`) thống nhất ở cả `video-build`, `video-make` và `video-scene`, **tách biệt hoàn toàn** file đầu ra (`_preview.mp4`) khỏi bản chính `.mp4` và `build-manifest.json` (`VK-31`) để việc duyệt nháp không bao giờ đè hoặc làm sai trạng thái bản cuối.
2. Giảm tải RAM khi render cảnh Remotion (`VP-022_en` chạm `94–96%` RAM với 24 clip) bằng **tiền sưởi tuần tự (`motion_cache` pre-warm)** trước khi mở pool worker Python và **ngân sách LRU động** (`auto_prune_entries` tỉ lệ theo số clip của dự án thay vì gắn cứng `64` hay `12`).
3. Tham số hóa backend đồ họa GPU cho `RemotionMotionRenderer` (`gl="angle"` mặc định trên máy có GPU tương thích + dự phòng an toàn, đo thực tế `4710 ms` so với `6135 ms` khi `gl=null` trên RTX 3060 ở `VA-31p_sc23_plinth`).
4. Vá lỗ hổng lint `LINT-OVERLAP` phát hiện ở `SC-21` (`VP-022_en`): mở rộng `layoutMath.mjs` + `TextOverlapRule` để kiểm cả va chạm giữa nhãn điểm dừng (`stop_*`) với `title_cartouche`, `compass_scale` và `legend_box` ngay bên trong `HistoricalMap`, đồng thời đánh giá đường nóng ghép khung đục toàn màn hình (`SequenceFootageClip` / `CvFrameBlender`) nhằm hạ mức `116 ms/khung` ở bản `1080p`.

> **Đổi sau khi đo (2026-11-29, [D-176](../../../Docs/Decisions/D-176_vidkit-preview-motion-phase-and-gl.md), owner đã duyệt (SRC-520)):** thay cho các điểm 2 đến 4 ở trên và các mục tiêu liên quan dưới đây: đệm theo dung lượng thay cho số mục động; `angle` chỉ tự bật cho `preview`; lint nhãn bản đồ làm ở `TextOverlapRule` (không sửa `layoutMath.mjs`); đường nhanh chỉ ở `footage-clip`; mục tiêu hạ 116 ms mỗi khung của bản 1080p **bỏ và chưa đo**.

## 2. Goals — measurable
| Metric | Today (measured 2026-11-29 on `VP-022_en`) | When the epic is done |
| :--- | :-: | :-: |
| Thời gian dựng nháp cả video dài ~8m10s | ~`1.737 s` (`29 phút` tại `1080p @ 30 fps`, `14.702` khung) | `--quality preview` (`854×480 @ 10 fps`, ~`4.900` khung) nhanh hơn ít nhất `4×–6×` và không ghi đè bản chính |
| Đỉnh RAM khi khởi chạy 24 clip Remotion | `94–96%` RAM (`chrome-headless-shell` bật song song từ worker Python) | Pre-warm tuần tự 1 luồng + `auto_prune_entries` động, không bật nhiều Chrome song song ngoài worker budget |
| Tốc độ render khung Remotion WebGL (`VA-31p` 30 khung) | `gl=null` (CPU SwiftShader) `6.135 ms` | Hỗ trợ DI `gl="angle"` (`4.710 ms`, giảm ~`23%`) kèm fallback an toàn |
| Kiểm tra đụng chữ trong `HistoricalMap` (`SC-21`) | `LINT-OVERLAP` chỉ kiểm va chạm với phụ đề/HUD ngoài; bỏ lọt `stop_*` đè `title_cartouche` | Bắt tự động mọi va chạm `stop_*` với `title_cartouche`/`compass_scale`/`legend_box` trong `lint-only` |

## 3. Child tasks, ordered by dependency
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-025A](completed/EPIC-025A_design-preview-profile-and-gpu-pipeline.md) | Thiết kế & khóa đặc tả `VK-94..97`: hồ sơ `--quality preview`, pre-warm `motion_cache`, cấu hình GPU `angle`, lint `stop_*` bản đồ và đường nhanh compositor (`Design` · Reasoning: `High`) | None | 🟡 | ✅ Done |
| [EPIC-025B](completed/EPIC-025B_implement-preview-gpu-and-lint-upgrades.md) | Cài đặt `--quality preview` (`480p @ 10 fps`), pre-warm + prune động, GPU `gl="angle"`, `TextOverlapRule` cho `stop_*` & tối ưu compositor (`Execution` · Reasoning: `Medium`) | EPIC-025A | 🟡 | ✅ Done |
| [EPIC-025C](completed/EPIC-025C_benchmark-and-review-pipeline.md) | Đo benchmark trên `VP-022_en`, rà soát độc lập `D-070`, kiểm định 4 tầng test và cập nhật `USAGE.md` (`Review` · Reasoning: `High`) | EPIC-025B | 🟡 | ✅ Done |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| 1. Khóa thiết kế & đặc tả (`A`) | Khóa `VK-94..97` trong `SPEC.md`, hợp đồng mô-đun `render_adapters` / `motion_cache` / `remotion_motion_renderer` / `text_overlap_rule`, và đưa `EPIC-025B` lên `Ready` | `check_docs.py` xanh; không vi phạm quy tắc DI `VK-43..50` |
| 2. Cài đặt, benchmark & rà soát (`B`, `C`) | `--quality preview` (`480p @ 10 fps`), pre-warm tuần tự, GPU `angle`, lint `stop_*` hoạt động; số đo trước/sau trên `VP-022_en` ghi đầy đủ; 4 tầng test và `EPIC-025C` ký `PASS` | Bảng đo thời gian/RAM trên `VP-022_en`; `python tools/vidkit/run_tests.py` PASS; biên bản `EPIC-025C` |

## 5. Out of scope
- Thay đổi chất lượng hoặc thuật toán lấy mẫu của bản giao hàng `--quality final` (`CvCubicSampler` theo `D-146` phải giữ nguyên 100% đầu ra hình ảnh).
- Viết lại toàn bộ bộ tổng hợp hình Python sang C++/CUDA (chỉ đánh giá tối ưu đường nóng PNG/NumPy nếu giữ nguyên byte ảnh cuối).
- Thay đổi file kịch bản hoặc thẩm mỹ riêng của `AMN-8`.

## Notes (newest first)
- **2026-11-29** — Khởi tạo `EPIC-025` trực tiếp theo chỉ đạo của Owner (`PRO-013 -> epic luôn`) kết hợp danh sách nâng cấp `vidkit` phát hiện trong quá trình dựng `VP-022_en`; mở sẵn `EPIC-025A` ở trạng thái `Ready`.
- **2026-11-29** — `A` và `B` xong; các mục tiêu và giả định đã đổi theo số đo ghi ở D-177/D-176 và ghi chú của `B`. Epic chưa đóng: `C` chưa chạy.
- **2026-11-29** — `C` rà hai vòng: FAIL, không còn lỗi chặn; chờ owner quyết (xem biên bản trong tác vụ `C`).
- **2026-11-29** — Đóng epic. Owner chấp nhận ([SRC-520](../../../Docs/README.md#7-source-register)): 16 golden đỏ và liên kết hỏng có sẵn; đỉnh RAM khi dựng chưa giảm; chưa dựng lại cả bản 1080p, mục tiêu hạ 116 ms mỗi khung đã bỏ; các test thêm sau vòng rà 2 chưa được rà lại; chưa có test hợp đồng cho `MotionCache`.
