# EPIC-054 — Vidkit Cinematic 2.5D và mix ưu tiên thoại

- **Status:** ✅ Done (10/10 — real-film Test150 tests waived by owner, 2026-12-25)
- **Origin:** Owner yêu cầu đánh giá spec và mở epic phát triển Vidkit. [SRC-692](../../../Docs/Evidence/SRC-692.txt)
- **North star:** [Đánh giá spec 2.5D](../../../Docs/Project-Management/Initiation-phase/De-risk/Vidkit-Cinematic-25D-Spec-Assessment.md)
- **Phases:** Charter dùng phạm vi owner gửi trong SRC-692. Discover và De-risk nằm ở task A/B và phép thử Test150. Ghi quyết định khi chốt phương án.
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Dependencies:** Hồ sơ VP-906, production map 348T, patch local cần định vị, linh kiện Vidkit hiện có và [EPIC-052](../EPIC-052_vidkit-host-utilisation/README.md) cho cấu hình hiệu năng.

## 1. Đầu vào và ràng buộc

Phát triển và kiểm thử Vidkit bằng fixture và video ngắn tượng trưng có lời thoại, nhiều lớp ảnh và chuyển cảnh. VP-906 và 348T là nguồn tham chiếu khi có sẵn. Các tính năng dùng chung phải hoạt động độc lập với một tập phim cụ thể. Scope depth bật theo shot.

## 2. Mục tiêu đo được

| Mục | Baseline | Điều kiện đích |
| :--- | :--- | :--- |
| Camera | Số liệu pilot ở SRC-692, chờ tái lập | 0 đảo hướng ngoài chủ đích, 0 nhảy biên cùng master trên fixture và video thử, có plot |
| Hình | Đối chiếu VP-906 đúng shot và bản | 3 cảnh tượng trưng có depth, hạt đọc được sau encode ở 480p/720p |
| Âm | Số liệu loudness ở SRC-692, chờ đo đúng file | Khoảng −14 LUFS, true peak ≤ −1 dBTP, nghe rõ trên điện thoại, stem và mux khớp timeline thử |
| Tích hợp | Khóa manifest ở A/B | Video thử tượng trưng có gói QC và 3 profile benchmark, hồi quy timeline cũ |

## 3. Child tasks

| Id | Kết quả và phân loại | Phụ thuộc | Rủi ro | Trạng thái |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-054A](completed/EPIC-054A_baseline-audit.md) | Khóa baseline VP-906, 348T và xác minh patch · Research · High | — | 🔴 | ✅ Done |
| [EPIC-054B](completed/EPIC-054B_design-contract.md) | Chốt hợp đồng renderer, QA và mix · Design · High | — | 🔴 | ✅ Done |
| [EPIC-054C](completed/EPIC-054C_camera-continuity.md) | Validator camera dựa trên transform khi render · Execution · High | B | 🔴 | ✅ Done (owner waiver) |
| [EPIC-054D](completed/EPIC-054D_depth-compositor.md) | Depth stack 2.5D có golden và đường dựng legacy · Execution · High | B | 🔴 | ✅ Done (owner waiver) |
| [EPIC-054E](completed/EPIC-054E_hero-layer-prep.md) | Tạo và kiểm ba bộ layer hero · Execution · High | B, D | 🔴 | ✅ Done (owner waiver) |
| [EPIC-054F](completed/EPIC-054F_practical-light-particles.md) | Hiệu chỉnh hạt và practical light sau encode · Execution · High | B, D | 🟡 | ✅ Done (owner waiver) |
| [EPIC-054G](completed/EPIC-054G_dialogue-first-audio.md) | Mix ưu tiên thoại, stem và QC mono · Execution · High | B | 🔴 | ✅ Done (owner waiver) |
| [EPIC-054H](completed/EPIC-054H_render-profile.md) | Đo bộ nhớ, cache và thời gian dựng · Execution · High | C, D, E, F, G | 🟡 | ✅ Done |
| [EPIC-054I](completed/EPIC-054I_test150-integration.md) | Dựng Test150 và đóng gói bằng chứng · Execution · High | C, D, E, F, G, H | 🔴 | ✅ Done (owner waiver) |
| [EPIC-054J](completed/EPIC-054J_independent-review.md) | Rà độc lập và trình duyệt Test150 · Review · High | I | 🔴 | ✅ Done (owner waiver) |

## 4. Phase exit criteria

| Mốc | Điều kiện qua | Bằng chứng |
| :--- | :--- | :--- |
| Baseline và thiết kế | Biết đúng phiên bản, phạm vi và xác định rõ cho đầu vào còn thiếu | Bảng nguồn, audit patch, hợp đồng render/QA/audio |
| Production QA | Test150 qua AC1–AC5 và các phép đo đã chốt | Build manifest/hash, kết quả test, layer sheet, motion plot, audio report, benchmark |
| Duyệt | Owner xem đúng file Test150 đã qua rà độc lập | Biên bản có hash và kết luận |

## 5. Bug / Regression bắt buộc khóa bằng test ([SRC-692](../../../Docs/Evidence/SRC-692.txt) §11)

| Bug ID | Tóm tắt lỗi | Task chịu trách nhiệm | Trạng thái mã hiện tại |
| :--- | :--- | :--- | :--- |
| `BUG-25D-01` | Depth layer đen khung do `ImageSampler.sample()` làm đục alpha | `EPIC-054D`, `EPIC-054I` | `composite_depth` dùng `warp_in` trực tiếp trên `picture.image` RGBA (bypass sampler đục); cần khóa thêm proof 1 frame + clip 5 s và cảnh báo frame đen |
| `BUG-CAM-01` | Camera template gây giật tới–lùi (36 đảo hướng zoom, 47 nhảy biên) | `EPIC-054C`, `EPIC-054I` | Đã có `linear` + `cinematic_continuity.py`; cần plot và xác minh Test150 |
| `BUG-FX-01` | Foreground hạt sáng biến mất sau encode 480p CRF28 | `EPIC-054F`, `EPIC-054I` | Đã có `cinematic_particles.py` + `practical_light`; cần calibrate metric + review mắt |
| `BUG-AUD-01` | Integrated LUFS đạt nhưng voice chìm, true peak vượt (+0,1 dBFS) | `EPIC-054G`, `EPIC-054I` | Đã sửa multi-cue sidechain + `video-sound --stems`; cần báo cáo dialogue-gated, limiter và kiểm loa điện thoại |
| `BUG-QC-01` | Báo PASS bằng spec/validator khi frame thật fail | `EPIC-054I`, `EPIC-054J` | Bắt buộc gate §9: frame composite thật, chuỗi frame move/cut, motion plot, audio report |

## 6. Giới hạn

Test150 dùng phạm vi đang hoạch định. Kịch bản, giọng khóa và storyboard dùng làm đầu vào. AI inpaint từ xa và render cả phim thuộc bước quyết định riêng. Merge/push implementation chờ chỉ đạo rõ sau gate.

## Notes

- **2026-12-25** — Đã mở kế hoạch và ghi nhận chênh phiên bản VP-906/348T. Theo chỉ đạo mới, phát triển Vidkit dùng dữ liệu tượng trưng. Audit patch và đối chiếu VP-906 tiếp tục khi nguồn có sẵn, không chặn việc thiết kế và thử công cụ.

