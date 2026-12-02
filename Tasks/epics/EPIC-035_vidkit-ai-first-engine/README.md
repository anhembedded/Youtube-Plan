# EPIC-035 — `vidkit` thành engine dựng AI-first: một triết lý chung, một module dịch ý định, và 14 khả năng còn thiếu

- **Status:** 🟡 Phase Triển khai (`5/21` task: U, A, B, C, D xong); kế tiếp `EPIC-035E` (`Ready`).
- **Origin:** Owner, chat 2026-12-02: *"OK, tạo epic, minh se giai quyet 14 vấn đề bạn vừa đưa ra đúng k"* ([SRC-533](../../../Docs/README.md#7-source-register)); rồi *"duyệt hướng AI-first. chăc phải có 1 module để lo cái này nhỉ? chưa module nào cũng phải lo AI first, tui nghĩ là phải có 1 triêt lý chung chứ?"* (duyệt hướng AI-first; muốn một triết lý chung cho mọi module, và một module lo việc này). Lập epic thẳng, không qua proposal, như EPIC-033 và EPIC-034.
- **North star:** [D-067](../../../Docs/Decisions/D-067_video-toolkit-vidkit-python.md) (bộ công cụ trong repo), [D-076](../../../Docs/Decisions/D-076_vidkit-no-hard-assumptions.md) (lõi không biết kênh), [D-077](../../../Docs/Decisions/D-077_vidkit-niche-packs.md) (gói ngách), [D-178](../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md) (danh mục khóa có kiểu), [D-191](../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) (kiểm bằng dữ liệu); kiến trúc `tools/vidkit/docs/SAD.md`.
- **Phases:** Charter: bỏ, owner duyệt thẳng phạm vi trong chat (SRC-533) · Discover: bỏ, dữ kiện là mã hiện có, khảo sát ngày 2026-12-02 ghi ở §2 · De-risk: viết, [S-1](../../../Docs/Project-Management/Initiation-phase/De-risk/EPIC-035_vidkit-intent/S1_intent-rewrite-sc3.md) (ý định dựng đúng `VP-021_en` SC-3, -85% dòng; owner yêu cầu), và EPIC-035B đo chi phí dựng của motion blur, 2.5D trước khi khóa · Decisions: hai bản ghi, triết lý và module `intent` (EPIC-035A), 14 khả năng (EPIC-035B).
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-196](../../../Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md) (triết lý AI-first & module `intent`, Proposed), [D-197](../../../Docs/Decisions/D-197_vidkit-fourteen-ai-first-capabilities.md) (14 khả năng AI-first, Proposed).
- **Dependencies:** [EPIC-034](../EPIC-034_vidkit-fast-inspection/README.md) (đã đóng: `--info`, lint bố cục, `--compare`, `video-sound` là cách kiểm mà mọi khả năng mới phải nối vào); [TASK-024](../../backlog/TASK-024_vidkit-robustness-and-sample-estimate.md) (đã đóng).

---

## 1. Decisions already made
1. **Người viết cảnh là AI.** AI viết `scenes.json`, không nhìn được chuyển động, chỉ "thấy" qua ảnh tĩnh, `--info`, lint. Owner duyệt bằng mắt trên ảnh và video. Mọi khả năng được thiết kế cho người viết này, không theo kiểu app kéo thả cho người (owner duyệt hướng AI-first, 2026-12-02).
2. **Một triết lý chung cho mọi module**, kiểm bằng máy, gồm năm nguyên tắc (A viết thành bản ghi triết lý của EPIC-035A và một mục mới của `.agents/rules/vidkit-code-rules.md`):
   1. Ý định trước, tọa độ sau: AI viết điều muốn có; engine tính vị trí và thời điểm; khóa thô chỉ là lối thoát.
   2. Mặc định từ gói ngách: gu (màu, tốc độ, cỡ chữ, kiểu vào ra) nằm ở gói, không chỉnh từng cảnh.
   3. Kiểm được không cần mắt: khả năng nào cũng hiện trong `--info`, `--compare` hay lint; chuyển động có số đo.
   4. Lỗi chỉ chỗ sửa: `pointer` và `fix`; mọi khóa có kiểu trong danh mục khóa.
   5. Thay đổi nhỏ: sửa một dòng, không chép lại cả cảnh.
3. **Một module `intent` dịch ý định thành lớp cấp thấp**, giữa `project` và `fx`/`scene`; `core`, `fx`, `scene` không biết gì về AI. Module báo lại nó đã dịch ra gì. A so phương án này với việc mở rộng module `niche` (đã có tình huống mẫu `SingleObjectRequest`…, chỉ dựng thử dùng) và chọn.
4. **14 khả năng** của bảng so với app dựng thông thường, mỗi khả năng làm theo năm nguyên tắc: kiểu vào ra và keyframe cho mọi lớp; mask và blend theo hiện vật; tông màu của ngách; motion blur tự động; hoạt họa chữ khớp lời; hình vẽ neo vào hiện vật; 2.5D parallax; âm thanh động; footage chống rung và đổi tốc độ; mẫu cảnh có tham số; một dự án hai định dạng; báo cáo chuyển động bằng số `video-motion` (thay `--watch`, vì `--watch` giúp người chứ không giúp AI); chuyển cảnh có tên; component Remotion dùng chung.
5. **Không thêm gói bên thứ ba** khi chưa có owner (quy tắc mã §5.7, cần owner duyệt). Khảo sát 2026-12-02: ffmpeg của máy này có `vidstabdetect`, `vidstabtransform`, `deshake`, `sidechaincompress`, `lut3d`, `curves`, `perspective`, `tmix`, `minterpolate`; Pillow có `ImageFilter.Color3DLUT`.
6. Các task cài đặt sửa chung nhiều tệp (`layer_factories.py`, danh mục khóa, USAGE, `KEYS.md`, `use-vidkit`), nên chạy **một chuỗi**, theo thứ tự B chốt.

## 2. Goals — measurable
| Metric | Today (đo 2026-12-02) | When the epic is done |
| :--- | :-: | :-: |
| Dòng `scenes.json` mỗi phút video | `VP-021_en`: 5.790 dòng cho 533,6 s, khoảng 651 dòng/phút | e.g. giảm ít nhất một nửa trên một video dựng lại bằng ý định (B đặt đích, đo ở T) |
| Thuộc tính animate được | Chỉ máy quay (`CameraKey`); mỗi FX một kiểu chuyển động cố định | Mọi lớp, qua kiểu có tên và khóa thô |
| Khả năng mới kiểm được không cần mắt | — | 14/14 có đầu ra trong `--info`, `--compare`, lint hay `video-motion`; test kiến trúc bắt khả năng thiếu |
| Tông màu chung một video | Không (hạt phim, vignette chỉ ở footage; FX-26 chỉ tông đêm) | Tông của gói ngách áp cả video; lint báo cảnh lệch |
| Nhạc dưới giọng | Một mức cố định | Tự hạ khi có giọng; đo bằng `video-sound` |
| Định dạng từ một dự án | Một | Hai (16:9 và 9:16), khung cắt theo `subjects` |
| Chuyển động dạng số | Không có | `video-motion` báo tốc độ, đoạn đứng yên, độ dài cú lia theo cảnh |
| Gói mới thêm | 0 | 0 (trừ khi owner duyệt) |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-035U](completed/EPIC-035U_spike-intent-rewrite.md) | Spike: một cảnh thật viết bằng ý định, trước và sau (`Research` · Reasoning: `High`) | None | 🔴 | ✅ Done (2026-12-02) |
| [EPIC-035A](completed/EPIC-035A_ai-first-philosophy-and-intent-module.md) | Triết lý AI-first (bản ghi triết lý của EPIC-035A, mục mới của quy tắc mã, SAD) và thiết kế module `intent` (`Design` · Reasoning: `High`) | None | 🔴 | ✅ Done (2026-12-02) |
| [EPIC-035B](completed/EPIC-035B_design-fourteen-capabilities.md) | Thiết kế 14 khả năng theo bản ghi triết lý của A (một bản ghi mới), đo chi phí dựng, thứ tự làm (`Design` · Reasoning: `High`) | A | 🔴 | ✅ Done (2026-12-02) |
| [EPIC-035C](completed/EPIC-035C_review-design.md) | Rà độc lập bản ghi của A và B (`Review` · Reasoning: `High`) | B | 🟡 | ✅ Done (2026-12-02, Vòng 2 PASS) |
| [EPIC-035D](completed/EPIC-035D_intent-module-and-ai-first-rules.md) | Cài module `intent` và các luật AI-first có test (`Execution` · Reasoning: `High`) | C | 🔴 | ✅ Done (2026-12-02) |
| [EPIC-035E](incomplete/EPIC-035E_animation-for-every-layer.md) | Kiểu vào ra có tên và keyframe cho mọi lớp (`Execution` · Reasoning: `High`) | D | 🔴 | 🔵 Planned (`Ready`) |
| [EPIC-035K](incomplete/EPIC-035K_parallax-depth.md) | 2.5D parallax từ lớp đã tách (`Execution` · Reasoning: `High`) | B (thứ tự) | 🟡 | 🔵 Planned (`Blocked`) |
| [EPIC-035N](incomplete/EPIC-035N_scene-templates.md) | Mẫu cảnh có tham số (`Execution` · Reasoning: `High`) | B (thứ tự) | 🟡 | 🔵 Planned (`Blocked`) |
| [EPIC-035O](incomplete/EPIC-035O_two-formats.md) | Một dự án hai định dạng (`Execution` · Reasoning: `High`) | B (thứ tự) | 🟡 | 🔵 Planned (`Blocked`) |
| [EPIC-035H](incomplete/EPIC-035H_motion-blur.md) | Motion blur tự động (`Execution` · Reasoning: `Medium`) | B (thứ tự) | 🟡 | 🔵 Planned (`Blocked`) |
| [EPIC-035F](incomplete/EPIC-035F_masks-and-blend.md) | Mask và blend theo hiện vật (`Execution` · Reasoning: `Medium`) | B (thứ tự) | 🟡 | 🔵 Planned (`Blocked`) |
| [EPIC-035G](incomplete/EPIC-035G_niche-look.md) | Tông màu của ngách, lint lệch màu (`Execution` · Reasoning: `Medium`) | B (thứ tự) | 🟡 | 🔵 Planned (`Blocked`) |
| [EPIC-035I](incomplete/EPIC-035I_text-animation.md) | Hoạt họa chữ có tên, khớp lời (`Execution` · Reasoning: `Medium`) | B (thứ tự) | 🟡 | 🔵 Planned (`Blocked`) |
| [EPIC-035L](incomplete/EPIC-035L_dynamic-audio.md) | Âm thanh động: tự hạ nhạc, tiếng nền (`Execution` · Reasoning: `Medium`) | B (thứ tự) | 🟡 | 🔵 Planned (`Blocked`) |
| [EPIC-035R](incomplete/EPIC-035R_shared-remotion-components.md) | Component Remotion dùng chung, props có kiểu và lint (`Execution` · Reasoning: `Medium`) | B (thứ tự) | 🟡 | 🔵 Planned (`Blocked`) |
| [EPIC-035J](incomplete/EPIC-035J_anchored-shapes.md) | Hình vẽ neo vào hiện vật (`Execution` · Reasoning: `Medium`) | B (thứ tự) | 🟢 | 🔵 Planned (`Blocked`) |
| [EPIC-035M](incomplete/EPIC-035M_footage-speed-and-stabilize.md) | Footage chống rung và đổi tốc độ neo vào lời (`Execution` · Reasoning: `Medium`) | B (thứ tự) | 🟢 | 🔵 Planned (`Blocked`) |
| [EPIC-035P](incomplete/EPIC-035P_video-motion-report.md) | `video-motion`: chuyển động bằng số (`Execution` · Reasoning: `Medium`) | B (thứ tự) | 🟢 | 🔵 Planned (`Blocked`) |
| [EPIC-035Q](incomplete/EPIC-035Q_named-transitions.md) | Chuyển cảnh có tên trong gói ngách (`Execution` · Reasoning: `Low`) | B (thứ tự) | 🟢 | 🔵 Planned (`Blocked`) |
| [EPIC-035S](incomplete/EPIC-035S_guides-and-workflows.md) | Đưa vào hướng dẫn và quy trình dùng `vidkit` (`Execution` · Reasoning: `Medium`) | D đến R | 🟢 | 🔵 Planned (`Blocked`) |
| [EPIC-035T](incomplete/EPIC-035T_review-d-to-s.md) | Rà độc lập D đến S, đo mục tiêu §2 trên một video dựng lại (`Review` · Reasoning: `High`) | S | 🟡 | 🔵 Planned (`Draft`) |

Thứ tự chạy của E đến R do B chốt; D luôn đi trước vì mọi khả năng dựa trên module `intent` và các luật AI-first.

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Thiết kế | bản ghi của A và B đạt rà độc lập; giá trị mới cần owner duyệt có `Q-nnn` và câu trả lời; D đến S đặt `Ready` | Biên bản C; DoR từng task |
| Nền | Module `intent` chạy trên dự án mẫu; luật AI-first có test, test kiến trúc đỏ khi một khả năng thiếu cách kiểm | Mục 6 của D |
| Triển khai | 14 khả năng chạy trên một dự án dọc và một dự án ngang thật; ảnh vàng không đổi trừ khi có lý do ghi lại; bốn mức test sạch | Mục 6 của E đến R |
| Đưa vào quy trình và rà | Hướng dẫn nêu khả năng ở đúng bước; T không còn lỗi chặn; số dòng mỗi phút đo trên một video dựng lại | Mục 6 của S; biên bản T |

## 5. Out of scope
Gom và đổi tên FX hiện có (việc sau, khi module `intent` đã có và đo được); giao diện kéo thả hay chế độ `--watch` cho người; mô hình AI ước độ sâu ảnh (cần gói mới, cần owner duyệt); thêm gói bên thứ ba khi owner chưa duyệt; sửa nội dung video đang làm.

## Notes (newest first)
- **2026-12-02** — EPIC-035D xong: cài `vidkit.intent` (`VK-113`), `VidkitError.pointer`, nối `SceneFileReader` + `video-frame --info --json`, thêm `test_ai_first_capabilities.py` và test 4 mức. Kế tiếp: `EPIC-035E`.
- **2026-12-02** — EPIC-035C xong (`PASS` Vòng 2): Vòng 1 `FAIL` (5 Chặn, 8 Lớn, 4 Nhỏ) đã sửa hết trong `D-196`, `D-197`, `SPEC.md`, `SAD.md`, `Docs/README.md`; Vòng 2 `PASS` (0 Chặn, 0 Lớn, 2 Nhỏ). Chờ owner duyệt `Q-046` để mở `EPIC-035D`.
- **2026-12-02** — EPIC-035B xong: viết [D-197](../../../Docs/Decisions/D-197_vidkit-fourteen-ai-first-capabilities.md) (14 khả năng, đo chi phí 1080p, thứ tự `D→S`), thêm `VK-113..127` (`S`) vào `SPEC.md`, điền DoR `D..R`. Kế tiếp: EPIC-035C.
- **2026-12-02** — EPIC-035A xong: viết [D-196](../../../Docs/Decisions/D-196_vidkit-ai-first-philosophy-and-intent-module.md) (5 nguyên tắc kiểm bằng máy, chọn module mới `intent`, ví dụ `SC-3` giảm 85–86%), nháp `vidkit-code-rules.md` §10, cập nhật `SAD.md` §1/§4, mở `Q-046`. Kế tiếp: EPIC-035B.
- **2026-12-02** — Spike U (owner yêu cầu): `VP-021_en` SC-3 viết lại bằng ý định, bung ra 12/12 khung giống từng điểm ảnh, phần riêng của cảnh 487 → 75 dòng; máy quay từ ý định 66 dòng, `push` khác khung tay ở một shot. Kế tiếp: EPIC-035A.
- **2026-12-02** — Lập epic. Khảo sát: 29 FX; chỉ máy quay có khóa; không có motion blur, LUT, ducking, hoạt họa chữ, 2.5D, hai định dạng; `scenes.json` của `VP-021_en` 5.790 dòng; module `niche` có tình huống ở mức ý định nhưng đường dựng thật không dùng.
