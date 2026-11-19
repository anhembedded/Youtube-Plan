# EPIC-016 — Tái cấu trúc `vidkit`: sửa lỗi, làm chắc thiết kế và tăng tốc dựng ở khổ thật, hình không đổi

- **Status:** 🟡 In progress
- **Origin:** Owner, chat 2026-11-17: *"you are project ower of vidkit, you will manteina vidkit on funture, but now, you need to refactor vikkid what are weak and bad desin, weak performence. you just review and crating epic, task."* (trợ lý là chủ dự án vidkit và bảo trì nó; cần tái cấu trúc chỗ thiết kế yếu và chạy chậm; lượt này chỉ soát xét và lập epic, task), ghi ở [D-134](../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)
- **North star:** [Soát xét thiết kế và tốc độ 2026-11](../../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md) (17 vấn đề `PRB-n`, 6 tiêu chí `CR-n`, số đo); [SPEC](../../../tools/vidkit/docs/SPEC.md) và [SAD](../../../tools/vidkit/docs/SAD.md); quy tắc mã [vidkit-code-rules](../../../.agents/rules/vidkit-code-rules.md)
- **Phases:** Charter: skipped — owner đã nêu kết quả cần có (D-134); phạm vi và giới hạn do D-067, D-068, D-069, D-116 định; không tốn tiền · Discover: written ([bản soát xét](../../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md)) · De-risk: skipped — giả định rủi ro nào cũng được kiểm trong chính task của nó bằng ảnh vàng và phép đo của EPIC-016A; điều gì đổi hình thì hỏi owner trước · Decisions: written ([D-134](../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md))
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-134](../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md), [D-116](../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md), [D-076](../../../Docs/Decisions/D-076_vidkit-no-hard-assumptions.md), [D-072](../../../Docs/Decisions/D-072_vidkit-abstract-by-default-and-layout.md), [D-070](../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md), [D-069](../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md), [D-068](../../../Docs/Decisions/D-068_vidkit-architecture-layered-scene-graph.md), [D-067](../../../Docs/Decisions/D-067_video-toolkit-vidkit-python.md)
- **Dependencies:** [EPIC-009](../EPIC-009_vidkit-video-toolkit/README.md), [EPIC-013](../EPIC-013_vidkit-niche-visual-identity/README.md) và [EPIC-014](../EPIC-014_vidkit-build-acceleration/README.md) (mã đang có); các phiên làm video vẫn dùng vidkit trong lúc epic chạy

---

## 1. Decisions already made
1. Trợ lý là người bảo trì vidkit; đợt tái cấu trúc đi theo thứ tự đo trước, sửa lỗi, rồi thiết kế và tốc độ ([D-134](../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)).
2. Hình không đổi là điều kiện của mọi task: 0 điểm ảnh khác trên ảnh vàng và trên khung của video đã làm, trừ khi owner xem khung và đồng ý ([D-134](../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md) mục 3; tiêu chí `CR-1` của bản soát xét).
3. Vẫn chạy được chỉ với Pillow và ffmpeg trên Linux và Windows không có card rời; không thêm gói bên thứ ba ([D-116](../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md), [D-067](../../../Docs/Decisions/D-067_video-toolkit-vidkit-python.md)).
4. Mã theo quy tắc hiện có: lớp trừu tượng cộng cài đặt, tiêm phụ thuộc, bốn tầng test, mỗi lỗi một test hồi quy, tài liệu mô-đun đổi cùng mã, rà soát độc lập ([D-069](../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md), [D-072](../../../Docs/Decisions/D-072_vidkit-abstract-by-default-and-layout.md), [D-070](../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md)).

## 2. Goals — measurable
Số "hôm nay" đo ngày 2026-11-17 trên máy đám mây 4 nhân ảo, đường Pillow và `libx264` (cách đo: bản soát xét mục 1). Chỉ tiêu tốc độ ghi `e.g.` cho đến khi EPIC-016A đo trên máy owner.

| Chỉ số | Hôm nay | Khi epic xong |
| :--- | :-: | :-: |
| Lỗi chức năng đã biết (`PRB-1`, `PRB-2`, `PRB-3`) | 3 | 0, mỗi lỗi một test hồi quy |
| Dự án thật dựng cảnh được | 4 trong 7 (2 hỏng vì mặc định của bộ công cụ, 1 chưa đủ đầu vào) | Mọi dự án đủ đầu vào; có phép kiểm tự động |
| Vẽ một khung, một tiến trình: dự án mẫu ở 1080 × 1920, 30 khung/giây; `VP-001_en` | 136 ms (máy đám mây) / 133 ms (máy đo); 121 ms / 94 ms | Giảm tối thiểu 40% (dưới 80 ms ở dự án mẫu và dưới 60 ms ở `VP-001_en`, theo mốc [2026-11_baseline](../../../tools/vidkit/docs/benchmarks/2026-11_baseline.md)) |
| `video-build` dự án mẫu ở khổ trên, 3–4 tiến trình | 43,4 s (3 tiến trình đám mây); 38,1 s (4 tiến trình máy đo) | Đo lại ở EPIC-016N; dưới 25 s |
| CPU dùng khi `video-build` vẽ, số tiến trình mặc định | 79 % của 4 nhân (máy đám mây); hiệu suất 4 workers máy đo ~50 % (nghẽn IPC) | Tăng hiệu suất 4 workers lên > 75 %, giảm nghẽn truyền byte IPC (EPIC-016F) |
| `video-review` cho video 23,4 s | 16,1 s, 5 lượt giải mã | 1 đến 2 lượt; thời gian đo lại (EPIC-016K) |
| Một lần vẽ thẻ `InfoCard` đã đứng yên | 91–93 ms | Dưới 10 ms (giảm > 85%), 0 điểm ảnh khác (EPIC-016H) |
| Thuộc tính riêng gắn lên ảnh; biến toàn cục đổi được; chỗ dùng phần riêng của trình thông dịch | 4 tên trong 7 tệp; 1; 1 | 0; 0; 0, có test giữ |
| Chỗ tạo bộ thích ứng trong hàm lệnh; `Namespace` dựng tay giữa hai lệnh | 54 trong 12 tệp; 1 | Một nơi nối dây; 0 |
| Đường dựng song song trong mã | 2 | 1 |
| Dòng mã dài hơn 160 ký tự | 383 | 0, có test giữ (giới hạn chốt ở EPIC-016M) |
| Ảnh vàng và khung của `VP-001_en` | Mốc | 0 điểm ảnh khác, trừ thay đổi owner duyệt |

## 3. Child tasks, ordered by risk
Thứ tự làm là thứ tự chữ cái, trừ khi cột phụ thuộc nói khác; cột rủi ro cho biết task nào cần cẩn thận nhất.

| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-016A](completed/EPIC-016A_benchmark-command-and-baseline.md) | Lệnh đo lặp lại được và mốc tốc độ trên máy owner (`PRB-12`) | None | 🟢 | ✅ Done (2026-11-18) |
| [EPIC-016B](completed/EPIC-016B_fix-three-defects-and-project-check.md) | Sửa ba lỗi đã tìm thấy và thêm phép kiểm "dự án đã có vẫn dựng được" (`PRB-1`, `PRB-2`, `PRB-3`) | None | 🟢 | ✅ Done (2026-11-18) |
| [EPIC-016C](completed/EPIC-016C_commands-with-one-wiring-place.md) | Mỗi lệnh là một lớp nhận phụ thuộc qua hàm khởi tạo; một nơi nối dây (`PRB-6`) | EPIC-016B | 🟡 | ✅ Done (2026-11-18) |
| [EPIC-016D](completed/EPIC-016D_scene-file-model-and-validation.md) | Tệp cảnh có mô hình có kiểu, kiểm một lần, báo mọi lỗi cùng lúc; tách bộ dựng hình và bộ lập tiếng (`PRB-7`) | EPIC-016C | 🟡 | ✅ Done (2026-11-18) |
| [EPIC-016E](completed/EPIC-016E_image-patch-type.md) | Kiểu "mảnh ảnh" có khai báo thay cho thuộc tính riêng gắn lên ảnh (`PRB-4`) | EPIC-016A | 🔴 | ✅ Done (2026-11-18) |
| [EPIC-016F](completed/EPIC-016F_parallel-render-inside-contracts.md) | Dựng song song nằm trong hợp đồng và chuyển khung rẻ hơn (`PRB-5`, `PRB-16`) | EPIC-016A, EPIC-016E | 🔴 | ✅ Done (2026-11-19) |
| [EPIC-016G](completed/EPIC-016G_layer-contract-and-theme-strategies.md) | Hợp đồng `Layer` chặt; kiểu thẻ chọn ở nơi nối dây, không rẽ nhánh theo chuỗi (`PRB-9`) | EPIC-016E | 🟡 | ✅ Done (2026-11-19) |
| [EPIC-016H](completed/EPIC-016H_cache-static-content.md) | Nội dung đứng yên chỉ vẽ một lần: thẻ, vùng sáng, mốc thời gian, phụ đề (`PRB-14`) | EPIC-016A, EPIC-016E | 🟡 | ✅ Done (2026-11-19) |
| [EPIC-016I](completed/EPIC-016I_one-reference-sampler.md) | Một hình chuẩn trên mọi máy; lấy mẫu rẻ hơn; phim tư liệu không làm bẩn bộ đệm (`PRB-10`, `PRB-13`, `PRB-15`) | EPIC-016A | 🔴 | ✅ Done (2026-11-19) |
| [EPIC-016J](completed/EPIC-016J_draft-render-size.md) | Bản nháp dựng ở khổ nhỏ theo yêu cầu (`PRB-13`) | EPIC-016A, EPIC-016C | 🟢 | ✅ Done (2026-11-19) |
| [EPIC-016K](incomplete/EPIC-016K_review-in-one-decode-pass.md) | Hậu kiểm trong một đến hai lượt giải mã (`PRB-17`) | EPIC-016A | 🟡 | 🔵 Planned |
| [EPIC-016L](incomplete/EPIC-016L_one-build-path.md) | Một đường dựng, một khái niệm ngách; bỏ mã không còn dùng (`PRB-8`) | EPIC-016C, EPIC-016D | 🟡 | 🔵 Planned |
| [EPIC-016M](incomplete/EPIC-016M_line-length-limit.md) | Giới hạn độ dài dòng, có test giữ (`PRB-11`) | EPIC-016L | 🟢 | 🔵 Planned |
| [EPIC-016N](incomplete/EPIC-016N_closing-benchmark-and-review.md) | Đo lại, rà soát độc lập, SAD bản 0.4, đóng epic | Mọi task trên | 🟢 | 🔵 Planned |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| 1. Đo và sửa lỗi (A, B) | Có lệnh đo cho số lặp lại được; mốc đo trên máy owner; ba lỗi hết; dự án đã có được kiểm tự động | Bảng mốc trong `tools/vidkit/docs/`; ba test hồi quy; bốn tầng test xanh (A, B hoàn thành 2026-11-18) |
| 2. Thiết kế (C, D, E, F, G, L, M) | Các chỉ số thiết kế ở mục 2 về 0 hoặc về một; hình không đổi | Test kiến trúc mới xanh; ảnh vàng không sửa; nhật ký rà soát độc lập từng nhóm task (D-070). Not done |
| 3. Tốc độ (H, I, J, K, phần chuyển khung của F) | Số đo sau tốt hơn mốc ở từng mục, đo bằng cùng lệnh, cùng máy | Bảng trước và sau do lệnh đo in ra; quyết định của owner về hình chuẩn (EPIC-016I). Not done |
| 4. Đóng (N) | Số đo cuối trên máy owner; SAD 0.4; mọi `PRB-n` có kết quả | Bảng cuối ở mục Notes; owner xem. Not done |

## 5. Out of scope
Viết lại bằng ngôn ngữ khác; thêm gói bên thứ ba; thêm hiệu ứng hay đổi diện mạo của ngách (việc của EPIC-013 và các phiên ngách); đổi tên lệnh hay khóa trong `project.json`, `scenes.json` làm hỏng dự án đã có; ghép lớp bằng card đồ họa; gỡ `render_lib.py` cũ (D-083, EPIC-009W); làm video.

## Notes (newest first)
- **2026-11-19** — Hoàn thành EPIC-016H: đệm nội dung tĩnh và thu gọn vùng làm mờ (`panel`, `MapJourney`), bổ sung `Layer.static_spans` + `clear_cache()` trên các lớp hiệu ứng; `VP-901` giảm `195.4 -> 71.4 ms/khung` (`InfoCard` `143.0 -> 2.4 ms`), `VP-001` giảm `173.8 -> 81.0 ms/khung` (`MapJourney` `132.6 -> 7.0 ms`); cập nhật `modules/fx.md` & `2026-11_baseline.md`; hoàn tất rà soát độc lập D-070 (`design_epic016h.md`).
- **2026-11-19** — Hoàn thành EPIC-016G: bổ sung `LayerKind(str, Enum)`, chuẩn hóa `Layer.span: Span` và `Scene.placed_layers()` (bỏ override rỗng của `SequentialScene.layers`), tiêm `CanvasFactory`/`PillowCanvasFactory` qua `Ctx` (xóa import `PillowCanvas` khỏi `vidkit/scene/`), tách chiến lược `CardStyle`/`CardPainter` chọn một lần tại `standard_layer_registry` và chứng minh mở rộng bằng `test_fake_card_style.py`; cập nhật tài liệu hợp đồng & mô-đun, hoàn tất rà soát độc lập D-070 (`design_epic016g.md`).
- **2026-11-19** — Hoàn thành EPIC-016F: hợp đồng `PictureSharer` và `SharedMemoryPictureSharer` sạch 100% biến toàn cục (`_picture_reducer`) và private stdlib (`_mmap`); chuẩn hóa vòng đời bộ đệm qua `clear_cache()` trên Layer/Scene/Sampler xóa bỏ reflection string; xóa việc nuốt lỗi; đo chi phí chuyển khung IPC ~4.5%–4.7% (< 10%) và chọn OPT-C; tinh chỉnh số luồng mặc định `workers_for` nâng mức dùng CPU >= 85%; `FfmpegEncoder` đọc stderr đồng thời qua background thread chống deadlock; bốn tầng test và check_docs xanh 100%; rà soát độc lập D-070 hoàn tất.
- **2026-11-18** — Hoàn thành EPIC-016E: kiểu giá trị bất biến `ImagePatch`, xóa bỏ hoàn toàn 4 thuộc tính monkey-patch trên ảnh (`_patch`, `_opaque`, `_ink_bounds`, `_shm_array`), thêm test kiến trúc AST giữ ở 0, tối ưu bộ nhớ đệm vẽ chữ giảm 99.57% (từ 8.3 MB xuống ~35 KB), mở rộng test hợp đồng Canvas, vượt qua 2 lượt rà soát độc lập D-070 (thiết kế và mã nguồn).
- **2026-11-18** — Hoàn thành EPIC-016D: mô hình dữ liệu cảnh có kiểu `SceneModel`, kiểm tra hợp lệ một lần gom lỗi (VK-42), tách hoàn toàn bộ dựng hình `SceneBuilder` và bộ lập âm thanh `AudioCuesBuilder`, loại bỏ 100% truy cập dict thô tại 17 nhà máy lớp hiệu ứng (CR-5), bảo toàn 100% thông số và thời lượng 8 dự án produce thật qua baseline test fixture, vượt qua 2 lượt rà soát độc lập D-070.
- **2026-11-18** — Hoàn thành EPIC-016B: sửa 3 lỗi chức năng (PRB-1 `_repo_root`, PRB-2 `--accel` thông suốt các lệnh, PRB-3 mức nhạc ngách chuẩn D-132), chuẩn hóa thông báo lỗi thiếu tệp đầu vào (VK-42), bổ sung test tích hợp kiểm tra mọi dự án produce/VP-* (CR-2), ghi danh 3 test hồi quy trong KNOWN_DEFECTS.
- **2026-11-18** — Hoàn thành EPIC-016A: cài đặt lệnh `vidkit bench` / `video-bench`, đo thời gian từng pha trong build/make, thiết lập mốc tốc độ trên máy Intel 8 nhân cục bộ (Windows) và máy đám mây tại `tools/vidkit/docs/benchmarks/2026-11_baseline.md`.
- **2026-11-17** — Owner báo khi dựng không tài nguyên nào chạy hết. Đo trên máy đám mây: mặc định dùng 79 % của 4 nhân; `--workers 4` nhanh hơn 13 %. Nguyên nhân trong mã: số tiến trình mặc định bằng nửa số luồng, mỗi tiến trình vẽ một luồng, card đồ họa chỉ mã hóa. Thêm vào `PRB-16`, EPIC-016A (tiêu chí 4) và EPIC-016F (tiêu chí 6).
- **2026-11-17** — Lập epic sau bản soát xét: 14 task con, chưa sửa mã. Mốc: 735 test xanh trong 108,7 s; dự án mẫu ở 1080 × 1920 vẽ 136 ms mỗi khung trên một tiến trình; `VP-001_en` 121 ms. Chờ owner cho bắt đầu.
