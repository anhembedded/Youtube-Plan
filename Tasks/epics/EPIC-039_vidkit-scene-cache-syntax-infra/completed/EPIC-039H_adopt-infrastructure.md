# EPIC-039H — Đưa lớp nền đã chọn vào vidkit (theo kết quả EPIC-039C và lựa chọn của owner)

**Status:** ✅ Done (2026-12-03), chờ rà độc lập ở EPIC-039I; owner chấp nhận −13% ([D-210](../../../../Docs/Decisions/D-210_accept-opencv-warp-13-percent.md))
**Task type:** Execution
**Reasoning demand:** High — thêm bộ vẽ hoặc bộ lọc mới sau cổng có sẵn, giữ ảnh vàng
**Readiness:** Ready — chỉ `Affine.warp` sang OpenCV (Q-054); làm mờ OpenCV chưa được duyệt nên không đụng
**Source:** Owner, chat 2026-12-03 ([SRC-547](../../../../Docs/README.md#7-source-register)): *"C. va cac de xuat ... tao epic cho tui di, them tinh nang thi ko ngai redesign cho phu hop nhe"*, rồi *"ko can viet pro-13, viet epic va task cho tat cac ddi"*.
**Risk:** 🟡 — bộ vẽ mới cho hình khác ảnh vàng
**Size:** L
**Epic:** [EPIC-039](../README.md)
**Gate:** Implement (bộ công cụ)
**Depends on:** [EPIC-039C](../completed/EPIC-039C_spike-infrastructure.md), [EPIC-039D](../completed/EPIC-039D_scene-cache.md) (mã lớp nền nằm trong dấu vân tay), câu hỏi owner của C

---

## 1. Context and problem

### 1.1 Context
Thêm gói vào đường dựng chính cần owner duyệt (quy tắc vidkit §5.7).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xem PRB-1..4 của EPIC-039C | — | thời gian dựng, chất lượng hình |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Project-Management/Initiation-phase/De-risk/EPIC-039_vidkit-infra/S1_infrastructure-spike.md` | khuyến nghị | Authoritative | sau C |
| .agents/rules/vidkit-code-rules.md | §1, §2, §5.7 | Authoritative | main |

### 1.4 Scope
- **In-scope:** cài đặt mới sau cổng `Canvas` hoặc bộ lọc; chọn bằng tham số; gói khai trong `pyproject.toml` như owner chọn
- **Out-of-scope:** gói owner không chọn
- **Invariants to preserve:** tệp mã tối đa 400 dòng, hàm tối đa 40 dòng; lớp trừu tượng ở `contracts/`, cài đặt ở `impl/`; `core`, `scene`, `fx` thuần (không đọc ghi tệp); chỉ `project` nối bộ phận cụ thể; test bốn mức (unit, module, integration, regression), mỗi `VK-nn` có test; lỗi có `pointer` và `fix`; không thêm gói bên thứ ba khi owner chưa duyệt; ảnh vàng (golden) không đổi trừ khi có lý do ghi ở `GOLDEN.md`; tài liệu SPEC, SAD, USAGE, KEYS, Vocabulary đổi cùng commit; Pillow vẫn là mặc định, lớp nền mới là cài đặt chọn thêm bằng tham số; ảnh vàng của Pillow không đổi; ảnh vàng hay sai lệch riêng cho lớp nền mới cần owner duyệt (sai lệch chỉ được siết); câu hỏi gói ghi thành `Q-nnn` trong `Docs/README.md` §5

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Tốc độ | đạt số đo ở C | PRB-1 |
| CR-2 | Hình | owner xem trên điện thoại | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Cài đặt mới qua test hợp đồng của cổng (CR-1, C3)
- [x] 2. Đo cả lần dựng `--quality final` và so với mốc (CR-2): đo 13,2% (134,6 s xuống 116,9 s); owner chấp nhận thay đích 26% ước ở C (D-210)
- [x] 3. Ảnh vàng của Pillow không đổi; ảnh vàng của lớp nền mới có lý do ở `GOLDEN.md` và owner đã duyệt (CR-2)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** cổng `ImageWarper` ở `core` (Pillow = `Affine.warp` cũ; OpenCV mới), đặt ở `Ctx.warper`, `project` chọn qua `make_warper` (final luôn OpenCV)
- **Rationale:** OpenCV đã nằm trong extra `motion`, không thêm gói; ngữ cảnh test dùng Pillow nên ảnh vàng không đổi
- **Decision / authority reference:** `Docs/Project-Management/Initiation-phase/De-risk/EPIC-039_vidkit-infra/S1_infrastructure-spike.md`

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `core/contracts/image_warper.py`, `core/impl/pillow_image_warper.py`, `core/impl/cv_image_warper.py` | cổng và hai bộ cài | test hợp đồng qua |
| 2 | `Ctx.warper`, `fx/impl/drawing.py` (`warp_in`), ba lớp `fx` | tiêm bộ làm méo | lớp gọi qua ngữ cảnh |
| 3 | `project/impl/render_adapters.py`, `video_build_cli.py` | `make_warper(accel, quality)` | final dựng bằng OpenCV |
| 4 | VP-025_vi | đo `--quality final` không đệm | số đo ở Resume |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** dừng nếu cần gói owner chưa duyệt

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/` | mã, test, pyproject |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 tools/vidkit/run_tests.py` | OK | xem commit | Pass |
| 2 | `python3 -m vidkit video-build <VP-025_vi> --quality final` | đạt số ở C | Resume: 157 s xuống 145 s (bớt 8%) | 13,2% (134,6 s xuống 116,9 s, hai lần mỗi bản); owner chấp nhận ở D-210 |
| 3 | `python3 -m unittest discover -s tests/regression -t .` (chạy trong `tools/vidkit`) | không đổi | 60 test hồi quy qua, không ảnh vàng nào đổi | Pass |

- **Independent review:** Pending — EPIC-039I

## Resume (optional; while unfinished)
- **Đã xác minh (2026-12-03):** cổng `ImageWarper` có hai bộ cài và test hợp đồng (`tests/module/core/test_image_warper.py`): sai khác trung bình so với Pillow dưới 1,0 trên 255 khi kéo và phóng, dưới 0,1 khi thu đúng một nửa, dưới 2,0 khi thu một phần ba (ảnh mẫu mượt, vùng đục; viền alpha chưa đo). Có sửa lệch nửa điểm ảnh giữa hai quy ước (Pillow lấy tâm điểm ảnh, OpenCV lấy góc), giảm sai khác khi phóng từ khoảng 1,8 xuống 0,7.
- **Đo thật (VP-025_vi, hộp 4 nhân, `--quality final`, không đệm):** "render and encode" 144,7 s so với 157 s mốc, bớt 8%, không phải 26% của S1: lớp trong suốt qua `warp` chỉ là một phần của bước vẽ trong video này. PSNR giữa bản dựng trước và sau là 48,9 dB trung bình, thấp nhất 41,8 dB (gồm cả nhiễu của bộ mã hóa x264, vốn đã khác nhau giữa hai lần chạy giống hệt).
- **Chưa làm:** đo riêng 4 cảnh chậm; owner xem hình trên điện thoại (CR-2) trước khi coi là xong; làm mờ OpenCV (không được duyệt); đo ảnh có alpha thật.


- **So sánh chuẩn bị 2026-12-03:** dựng lại VP-025_vi tại 3, 15, 30, 45 và 60 giây bằng `video-frame --accel pillow` và `--accel fast` (OpenCV 5.1.0.95); tờ so sánh tạm tại `/workspace/epic39-review/`. Owner chưa duyệt hình; so sánh này là khung tĩnh, chưa thay cho kiểm tra chuyển động hoặc phép đo bốn cảnh.

- **Owner xem (chat 2026-12-03):** nhận xét hai ảnh giống nhau, không thấy khác biệt. Đây là nhận xét trên các ảnh được trình, chưa phải phép đo chuyển động hoặc bốn cảnh chậm.

**Đo VP-025_vi theo cảnh (2026-12-03, `video-frame`, OpenCV 5.1.0 cài tạm ở `/tmp`, trung vị 5 lần, 1 lần chạy nóng trước, máy 4 nhân của phiên cloud; mỗi lần đo gồm khoảng 1,8 s khởi động tiến trình):**

| Trường hợp | `pillow` | `fast` (OpenCV) | Sau khi trừ 1,8 s khởi động |
| :--- | :-: | :-: | :-: |
| 1 khung giây 0,1 (chỉ khởi động) | 1,84 s | 1,82 s | — |
| SC-1 (3 khung) | 3,59 s | 3,20 s | 1,75 → 1,38 s (−21%) |
| SC-2 (3 khung) | 4,06 s | 3,23 s | 2,22 → 1,41 s (−36%) |
| SC-3 bản đồ (3 khung) | 2,22 s | 2,22 s | không đổi |
| SC-4 (3 khung) | 1,29 s | 1,31 s | không đổi (khung này nhẹ) |
| SC-5 (3 khung) | 1,99 s | 2,03 s | không đổi |
| Cả video, 23 khung (mỗi 3 s) | 12,08 s | 9,83 s | 10,2 → 8,0 s (−22%) |

Đọc: lợi ở cảnh có lớp biến đổi `warp` (SC-1, SC-2); bản đồ (`MapPlate`, phép nhìn xa `PERSPECTIVE`) và cảnh nhẹ không đổi. Tổng cả video −22% (bỏ khởi động) so với đích 26%: **chưa đạt AC2**, và đây chưa phải 4 cảnh chậm của D-200 §2 (đó là phép đo vi mô, S1 đã ghi không tái tạo được) mà là khung thật của VP-025_vi. Việc làm tiếp cho đủ đích: thay `PERSPECTIVE` của `MapPlate` bằng OpenCV (đo SC-3), đo ảnh có alpha thật, đo lại cả lần dựng `--quality final`. Hạn chế: một máy, một video, một người đo; số đo tính cả khởi động nên ratio thô thấp hơn thực.

**Đo thay PERSPECTIVE và làm mờ bằng OpenCV (2026-12-03, một máy cloud 4 nhân, OpenCV 5.1.0, trung vị 5 lần):**
- **PERSPECTIVE:** SC-3 của VP-025_vi có `"tilt": false`, không gọi PERSPECTIVE lần nào; không `scenes*.json` nào trong repo dùng `"tilt": true` hoặc `tilt_deg`. Pillow 61 ms mỗi lần ở 1080×1920; OpenCV 1,5 ms với alpha thẳng (viền lem) nhưng 59 ms khi nhân alpha trước bằng float. Không có video hưởng lợi nên không làm.
- **Làm mờ Gauss (owner duyệt 2026-12-03, sau số đo dưới đây chưa viết mã):** Pillow gần như không đổi theo bán kính (khoảng 43 ms ở 1080×1920, 105 đến 120 ms ở 2048×2048). `cv2.GaussianBlur` nhanh ở bán kính nhỏ (r 5 đến 7: 14 ms, nhanh gấp 3 đến 8 lần), ngang ở r 16, và **chậm hơn nhiều ở bán kính lớn** (r 46: 303 đến 538 ms; r 110: 1,8 đến 2,2 s). Chênh lệch điểm ảnh so với Pillow: tối đa 3 trên 255, trung bình dưới 0,2. Ở SC-3 bốn chỗ làm mờ tốn nhất là `_bloom` (r khoảng 7), `_reflection` (r khoảng 15), `_hatch_land` (r khoảng 5) và nền sáng ở `paint_clean_dark_chart` (r khoảng 46); chỉ hai chỗ đầu có lợi, ước tiết kiệm vài chục ms mỗi khung, khoảng vài phần trăm một cảnh bản đồ ngắn, không đủ để cả video từ −22% lên −26%. Khác biệt lớn hơn cần làm mờ trên ảnh thu nhỏ (xấp xỉ, không phải bản sao của Pillow), việc cần owner duyệt riêng.
- **Kết luận:** AC2 của H vẫn chưa đạt đích 26% (đo được −22% cả video, chưa phải cả lần dựng `--quality final`). Quyết định đang chờ owner: chấp nhận số đo hiện có, hoặc duyệt làm mờ ảnh thu nhỏ, hoặc đo lại cả lần dựng `--quality final` rồi quyết.

**Đo cả lần dựng `--quality final` (2026-12-03, VP-025_vi, 67 s, `video-build --quality final --scene-cache off`, máy cloud 4 nhân, mỗi bản 2 lần xen kẽ cũ, mới, cũ, mới, mỗi bản một thư mục riêng, OpenCV 5.1.0 cài tạm ở `/tmp`):** bản cũ là mã ngay trước warper OpenCV (commit `bc93284`, Pillow `Affine.warp`); bản mới là mã hiện tại (`CvImageWarper`).

| Bản | Lần 1 | Lần 2 | Trung bình | Pha "render and encode" (lần 1, lần 2) |
| :--- | :-: | :-: | :-: | :-: |
| Cũ (Pillow) | 135,8 s | 133,4 s | 134,6 s | 131,6 s, 129,3 s |
| Mới (OpenCV warp) | 117,0 s | 116,9 s | 116,9 s | 112,8 s, 112,4 s |

Bớt **13,2%** cả lần dựng và **13,6%** pha vẽ và mã hóa (trung bình hai lần; hai lần mỗi bản chênh nhau dưới 2%). **Chưa đạt đích 26%** của S1 (đích ước từ hồ sơ vẽ, chưa từng đo cả lần dựng). Bốn mốc đo khác nhau: `video-frame` cho −22% (chưa trừ hết nhiễu khởi động), cả lần dựng sớm là −8% (một lần), nay −13%. Hạn chế: một máy, một video, hai lần mỗi bản; chưa so điểm ảnh của hai video (lần trước PSNR 48,9 dB trung bình, 41,8 dB thấp nhất).

Quyết định cần owner cho AC2: chấp nhận −13% (đích 26% là ước từ hồ sơ, chưa phải tiêu chí đo; chỉ owner được đổi), hoặc duyệt làm mờ ảnh thu nhỏ ở bản đồ để thêm vài phần trăm, hoặc giữ H mở.

**Đóng (2026-12-03):** owner chọn *"1 đi, chấp nhận -13% và đóng H"* ([D-210](../../../../Docs/Decisions/D-210_accept-opencv-warp-13-percent.md)). Không làm `PERSPECTIVE` và làm mờ OpenCV. Còn lại: rà độc lập ở EPIC-039I.
