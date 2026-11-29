# EPIC-025A — Thiết kế và khóa hợp đồng `--quality preview` (`480p @ 10 fps`), tối ưu GPU/RAM và nâng cấp `vidkit` (`VK-94..97`)

**Status:** ✅ Done (2026-11-29)
**Task type:** Design
**Reasoning demand:** High — Cần phối hợp sạch giữa `core`/`scene`/`media`/`qa`/`project` để: (1) thêm `--quality preview` làm co cả độ phân giải và `fps` mà không làm sai thời lượng âm thanh hay phá `build-manifest.json`; (2) ngăn tranh chấp Chrome đa luồng + bảo đảm LRU `motion_cache`; (3) cấu hình GPU `gl="angle"` qua DI; và (4) khóa kiểm va chạm nhãn `stop_*` trong `HistoricalMap`.
**Readiness:** Ready — hợp đồng thiết kế khóa trong cùng phiên (SPEC, D-177/D-176); đã thực thi.
**Source:** Owner chat ngày `2026-11-29` (*"Vạy ko pahri final thì chỉ cần chất lượng 10 frame/s và 480p là được"*, *"PRO-012 , PRO-013 nên là epic luôn ko cần proposal. với check xem quá trình làm video này có case stydy nào ko, có cần nâng cấp Vidkit gì ko?"*).
**Risk:** 🟡 — Thay đổi `fps` trong `scaled_project` tác động dây chuyền đến `CumulativeBoundary`, `SequenceFootageClip`, `RemotionMotionRenderer`, `WordSceneAligner` và `ProbeFactsChecker`.
**Size:** M — Thiết kế 4 mã yêu cầu `VK-94..97`, cập nhật `SPEC.md`/`CONTRACTS.md`/`modules/`/`VOCABULARY §4`, và điền trọn bảng `DoR-1..7` cho `EPIC-025B`.
**Epic:** [EPIC-025](../README.md)
**Gate:** De-risk / Toolkit
**Depends on:** [D-069](../../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md), [D-146](../../../../Docs/Decisions/D-146_vidkit-reference-sampler-opencv-cubic.md), [D-171](../../../../Docs/Decisions/D-171_pro009-remotion-supplementary-motion-engine.md).

---

## 1. Context and problem

### 1.1 Context
Quá trình dựng bản `1080p @ 30 fps` của `VP-022_en` (*silk-road-persia-tang-nara-2026*, `490 s` / `14.702` khung hình) làm lộ rõ 5 điểm nghẽn và thiếu sót trong `vidkit`:
1. Đang chỉ có `--quality sample` (vẫn chạy đủ `1080p @ 30 fps`, chỉ nới encoder) và `--draft-scale` chỉnh tay tách rời; chưa có một chế độ `--quality preview` (`480p @ 10 fps`) để dựng nhanh kiểm tra mạch truyện.
2. Khi 24 clip Remotion chưa có trong cache, nhiều tiến trình worker Python cùng gọi `LazyMotionFootageClip` khởi động nhiều `chrome-headless-shell` song song khiến RAM máy bật lên `94–96%`; ngoài ra `auto_prune_entries` trước đây phải nâng tay lên `64` trong `video_build_cli.py`.
3. `render_bridge.mjs` gọi `selectComposition`/`renderFrames` với mặc định `gl=null` (CPU SwiftShader); benchmark trực tiếp trên RTX 3060 (`30` khung `VA-31p_sc23_plinth`) cho thấy `gl=angle` mất `4.710 ms` so với `6.135 ms` của `gl=null` (~`23,2%` nhanh hơn).
4. `TextOverlapRule` chỉ kiểm `layout_boxes` với phụ đề và `FX-19/20`, chưa kiểm va chạm giữa các nhãn `stop_*` và `title_cartouche`/`compass_scale`/`legend_box` bên trong cùng một `HistoricalMap` — nên sự cố chữ `SC-21` đè gần `title_cartouche` không bị `LINT-OVERLAP` bắt tự động.
5. Vòng ghép khung Python đạt `116 ms/khung` (`1.710,6 s` cho `14.702` khung hình `1080p`) phần lớn do đọc/resample/ghép lại nhiều lớp ảnh tĩnh và chuỗi PNG toàn khung.

### 1.2 Core problems (`PRB-1..PRB-5`)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Dựng kiểm tra một video dài 8 phút mất ~29 phút | Chưa có `--quality preview` giảm đồng thời khổ `480p` và `10 fps` | `video_build_cli.py`, `video_make_cli.py`, `render_adapters.py`, `VK-32` |
| PRB-2 | Đỉnh RAM `94–96%` và nguy cơ tự xóa mất cache khi nhiều clip Remotion | Lazy render chạy đồng thời trong worker pool; `auto_prune_entries=64` là số cố định | `motion_cache.py`, `lazy_motion_clip.py`, `video_build_cli.py` |
| PRB-3 | Remotion WebGL Three.js render chậm bằng SwiftShader CPU mặc định | `render_bridge.mjs` chưa nhận `gl` qua DI/request từ `RemotionMotionRenderer` | `remotion_motion_renderer.py`, `render_bridge.mjs` |
| PRB-4 | `LINT-OVERLAP` bỏ lọt va chạm nhãn `stop_*` đè khung tiêu đề/chú giải bản đồ | `TextOverlapRule._check_maps` chỉ so với `shown` ngoài bản đồ và `_band` | `text_overlap_rule.py`, `layoutMath.mjs` |
| PRB-5 | Thời gian ghép 1 khung `1080p` dài (`116 ms/khung`) | Chưa có đường nhánh bỏ qua alpha-blend / resample thừa cho lớp phủ kín đục 1:1 | `ffmpeg_footage_source.py`, `render_adapters.py` |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/SPEC.md` | `#3.5b` & `#3.7` (`#L81-L152`) | Authoritative | `v0.5` (tới `VK-92`) |
| `tools/vidkit/vidkit/project/models/options.py` | `BuildOptions`, `MakeOptions` (`#L31-L74`) | Reference | Hiện hành |
| `tools/vidkit/vidkit/project/impl/video_build_cli.py` | `add_build_arguments`, `_motion_cache`, `StandardBuildCommand` (`#L34-L206`) | Reference | Hiện hành |
| `tools/vidkit/vidkit/project/impl/video_make_cli.py` | `add_make_arguments` (`#L39-L95`) | Reference | Hiện hành |
| `tools/vidkit/vidkit/project/impl/render_adapters.py` | `make_sampler`, `make_blender`, `scaled_project` (`#L39-L107`) | Reference | Hiện hành |
| `tools/vidkit/vidkit/media/impl/motion_cache.py` | `ContentAddressedMotionCache` (`#L51-L185`) | Reference | Hiện hành |
| `tools/vidkit/vidkit/media/impl/remotion_motion_renderer.py` | `RemotionMotionRenderer.__init__`, `_run_bridge` (`#L25-L96`) | Reference | Hiện hành |
| `tools/vidkit/vidkit/qa/impl/text_overlap_rule.py` | `TextOverlapRule._check_maps` (`#L68-L81`) | Reference | Hiện hành |
| `tools/vidkit/remotion/scripts/render_bridge.mjs` | `selectComposition`, `renderFrames` (`#L140-L163`) | Reference | Hiện hành |
| `tools/vidkit/remotion/src/core/layoutMath.mjs` | `computeHistoricalMapLayoutBoxes` (`#L101-L132`) | Reference | Hiện hành |

### 1.4 Scope
- **In-scope:** Khóa thiết kế và 4 mã yêu cầu mới (`VK-94` hồ sơ `--quality preview`, `VK-95` pre-warm tuần tự & LRU budget động cho `MotionCache`, `VK-96` cấu hình DI backend GPU `gl` cho `RemotionMotionRenderer`, `VK-97` kiểm va chạm `stop_*` trong `HistoricalMap` + thiết kế tối ưu đường nhanh compositor đục 1:1); cập nhật `SPEC.md`, `CONTRACTS.md`, `modules/`, `VOCABULARY §4`; và hoàn thiện `EPIC-025B` lên `Ready`.
- **Out-of-scope:** Sửa mã Python/JS cài đặt (thuộc `EPIC-025B`), hoặc thay đổi hành vi của `--quality final`.
- **Invariants to preserve:** `--quality final` giữ nguyên 100% đầu ra hình ảnh (`CvCubicSampler`, `30 fps`, không mất chi tiết); mặc định khi không bật `--quality preview` phải qua toàn bộ test hồi quy cũ; không được để bản `preview` ghi đè `.mp4` hay `build-manifest.json` chính của dự án; mọi lớp mới tuân thủ `vidkit-code-rules.md`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Hợp đồng `--quality preview` rõ ràng, cách ly bản chính | Định rõ quy tắc quy đổi kích thước `480p`, `fps=10`, hậu tố `_preview.*`, căn thời lượng audio-video không lệch `ProbeFactsChecker` | PRB-1 |
| CR-2 | Kiến trúc DI cho pre-warm, cache động & GPU `gl` | Không hardcode tham số toàn cục; pre-warm dùng giao diện `MotionCache`; cấu hình GPU tiêm qua constructor/options có fallback an toàn | PRB-2, PRB-3 |
| CR-3 | Phủ lỗ hổng lint `HistoricalMap` & đường tối ưu compositor | Đặc tả rõ ma trận kiểm va chạm `stop_*` ↔ `chrome`, và đường kiểm định byte-equivalence cho compositor | PRB-4, PRB-5 |
| CR-4 | Sẵn sàng thực thi cho `EPIC-025B` | `EPIC-025B` đủ `DoR-1..DoR-7` ở trạng thái `Ready`, 0 lỗi `check_docs.py` | PRB-1..PRB-5 |

## 3. Acceptance criteria
- [x] 1. Bổ sung và khóa `VK-94..VK-97` vào `tools/vidkit/docs/SPEC.md` và `Docs/VOCABULARY/README.md` §4 (`O2`, `C3`, `D-069`, `D-075`).
- [x] 2. Cập nhật thiết kế trong `tools/vidkit/docs/CONTRACTS.md`, `modules/project.md`, `modules/media.md`, `modules/qa.md`, `modules/core.md` (chi tiết `--quality preview`, pre-warm + prune budget, `gl_backend` DI, `TextOverlapRule` nội bộ bản đồ, fast-path copy toàn khung) (`AC3`, `R-40`, `D-069`, `D-072`).
- [x] 3. Ghi quyết định thiết kế mới tại `Docs/Decisions/` (nếu chốt lựa chọn công cụ/thông số mặc định mới) và nâng `EPIC-025B` lên `Readiness: Ready` với đủ bảng `DoR-1..DoR-7` (`O2`, `D-069`).

## 4. Approach

### 4.1 Selected solution
> Đã thay bằng [D-176](../../../../Docs/Decisions/D-176_vidkit-preview-motion-phase-and-gl.md) sau khi đo (đệm theo dung lượng, `angle` chỉ cho `preview`, đường nhanh chỉ ở FX-17); phần dưới giữ làm lịch sử.

- **Locked option / approach:**
  1. **`--quality preview` (`VK-94`):** Mở rộng `--quality` thành `("preview", "sample", "final")`. Khi chọn `preview`: `scaled_project` đưa cạnh ngắn về `480 px` (làm tròn chẵn: `854×480` với `16:9`, `480×854` với `9:16`), giữ `fps = 10` (hoặc `--fps` nếu thiết kế mở cho `preview`), chọn `EncodeProfile.preview()` (`fast/ultrafast`), xuất `<name>_preview.mp4` / `_preview.srt` / `_preview_mix.wav` và **không** ghi đè `build-manifest.json` chính của `video-make` (hoặc tách manifest preview riêng).
  2. **Pre-warm tuần tự & LRU động (`VK-95`):** Bổ sung phương thức chuẩn bị trước (pre-warm) cho mọi khóa `MotionSpec` trước khi pool worker dựng khung bắt đầu, để mỗi lần chỉ một tiến trình `node`/`chrome-headless-shell` chạy tuần tự ở cấu hình `concurrency` có kiểm soát; tự động tính `auto_prune_entries = max(64, len(project_motions) * 2)` thay vì hằng số nhỏ.
  3. **GPU `gl` qua DI (`VK-96`):** `RemotionMotionRenderer` nhận `gl_backend: str = "angle"` (từ `BuildOptions` / config, giá trị hợp lệ `angle | vulkan | swangle | null | auto`) và truyền qua `request` / `--gl` vào `render_bridge.mjs` (`selectComposition` & `renderFrames` / `renderStill`).
  4. **Lint nhãn bản đồ nội bộ & Compositor nhanh (`VK-97`):** Mở rộng `TextOverlapRule` để kiểm thêm cặp va chạm giữa các `box` có `id.startswith("stop_")` với `{title_cartouche, compass_scale, legend_box}` cùng cảnh; đồng thời thiết kế fast-path khi ảnh nguồn đã khớp đúng `(width, height)` canvas và không alpha trong suốt (`opaque`, `alpha=1.0`, `crop == canvas`), kèm test byte-equivalence kiểm tra không sai lệch pixel trên bản `final`.
- **Rationale:** Giải quyết đồng bộ cả hai nhu cầu thực tế sau `VP-022_en`: rút ngắn vòng lặp duyệt kịch bản/chuyển động từ ~29 phút xuống vài phút bằng `480p @ 10 fps`, và tăng hiệu năng/độ ổn định của đường `1080p` final mà không đổi chất lượng khung hình.
- **Decision / authority reference:** [D-069](../../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md), [D-146](../../../../Docs/Decisions/D-146_vidkit-reference-sampler-opencv-cubic.md), [D-171](../../../../Docs/Decisions/D-171_pro009-remotion-supplementary-motion-engine.md), [D-174](../../../../Docs/Decisions/D-174_amn8-pro011-asset-pack-remotion-webgl-fx.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/docs/SPEC.md`, `Docs/VOCABULARY/README.md` | Thêm và khóa `VK-94..VK-97` kèm thuật ngữ tương ứng | Đặc tả và từ điển thống nhất |
| 2 | `tools/vidkit/docs/CONTRACTS.md`, `modules/project.md`, `modules/media.md`, `modules/qa.md`, `modules/core.md` | Cập nhật hợp đồng `MotionCache`, `RemotionMotionRenderer`, `BuildOptions`, `TextOverlapRule`, `FrameBlender` & kế hoạch 4 tầng test | Giữ vững ranh giới DI và khả năng kiểm định offline |
| 3 | `Docs/Decisions/` & `Docs/README.md` | Ghi quyết định khóa mặc định `--quality preview` & `gl_backend` | Truy vết rõ ràng lý do kỹ thuật |
| 4 | `EPIC-025B` (`incomplete/EPIC-025B_*.md`) & `README.md`/`TRACKING.md` | Điền trọn bảng `DoR-1..DoR-7`, chỉ định dòng mã và test cụ thể, chuyển `EPIC-025B` sang `Readiness: Ready` | `check_docs.py` xanh, sẵn sàng cài đặt |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** Nếu một máy chạy trên môi trường headless Linux không có GPU thật khi dùng `gl="angle"`, `RemotionMotionRenderer` phải hỗ trợ cờ `--gl null` (hoặc fallback rõ ràng qua config, tuyệt đối không làm gãy `test_dependencies.py`).
- **Stop conditions:** Dừng ngay nếu: (1) phương án `preview` làm sai độ dài video vượt quá `1/fps` hoặc ghi đè `.mp4` `final`; (2) bất kỳ tối ưu hóa compositor nào tạo sai lệch pixel dù nhỏ trên `--quality final`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/SPEC.md`, `CONTRACTS.md`, `modules/*.md`, `Docs/VOCABULARY/README.md` | Khóa `VK-94..VK-97` và thiết kế các mô-đun liên quan |
| `Docs/Decisions/` & `Docs/README.md` | Quyết định thiết kế nếu có thông số mặc định mới |
| `Tasks/epics/EPIC-025_.../incomplete/EPIC-025B_*.md` | Hợp đồng `Execution` đạt chuẩn `Ready` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Kiểm `VK-94..VK-97` trong `SPEC.md`, `VOCABULARY` và chạy `python3 .github/scripts/check_docs.py --diff --skip-tests` | 0 lỗi | `VK-94..97` trong SPEC, D-176, thiết kế `project`/`media`/`qa`, CONTRACTS; `check_docs.py` khi đóng | Pass |
| 2 | Đối chiếu sơ đồ & hợp đồng mô-đun với `.agents/rules/vidkit-code-rules.md` | 0 vi phạm DI/layering | `VK-94..97` trong SPEC, D-176, thiết kế `project`/`media`/`qa`, CONTRACTS; `check_docs.py` khi đóng | Pass |
| 3 | `python3 .github/scripts/status_page.py && python3 .github/scripts/check_docs.py --skip-tests` | `EPIC-025B` ở `Readiness: Ready`, exit 0 | `VK-94..97` trong SPEC, D-176, thiết kế `project`/`media`/`qa`, CONTRACTS; `check_docs.py` khi đóng | Pass |

- **Independent review:** Chuyển sang `EPIC-025C` để rà chéo sau khi `B` cài đặt và benchmark xong.

## Notes (written when done)
- Đo trước khi chốt thiết kế đã bác ba giả định của epic (D-176 §1): 116 ms mỗi khung chủ yếu là dựng Remotion lười, không phải ghép hình; đệm 39,7 GiB nên giới hạn theo số mục là sai; `angle` đổi điểm ảnh.
