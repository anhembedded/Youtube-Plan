# D-205 — `vidkit`: dựng lại chỉ cảnh đã đổi, cú pháp cảnh cho AI, và cách thử lớp nền

**Scope:** [EPIC-039](../../Tasks/epics/EPIC-039_vidkit-scene-cache-syntax-infra/README.md)
**Date:** 2026-12-03
**Status:** Proposed (owner đã trả lời Q-051 đến Q-054; EPIC-039B xong; chờ Planner điền DoR của D đến G)
**Decided by:** Pending — [EPIC-039A](../../Tasks/epics/EPIC-039_vidkit-scene-cache-syntax-infra/completed/EPIC-039A_design-cache-syntax-infra.md) viết (2026-12-03), [EPIC-039B](../../Tasks/epics/EPIC-039_vidkit-scene-cache-syntax-infra/completed/EPIC-039B_review-design.md) rà; owner đã trả lời Q-051 đến Q-054 (SRC-548)
**Answers (optional):** SRC-547

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | confirmed from a named source, with the date checked |
| 🔵 Proposed | an option awaiting a decision |
| 🟢 Owner decision | decided by the owner; quoted, then translated |
| ❓ Open | blocks the named phase until answered |

## 1. Context
Owner chọn làm cả ba việc (SRC-547): dựng lại chỉ cảnh đã đổi, cú pháp cảnh cho AI, và thử các lớp nền; cho phép thiết kế lại khi thêm tính năng. Vấn đề đã thấy khi soát mã: [README của EPIC-039 §1a](../../Tasks/epics/EPIC-039_vidkit-scene-cache-syntax-infra/README.md#1a-vấn-đề-đã-thấy-soát-mã-2026-12-03). Số đo: [S1](../Project-Management/Initiation-phase/De-risk/EPIC-039_vidkit-infra/S1_infrastructure-spike.md). Đây là bản thiết kế, chưa phải mã: D đến H viết mã sau khi EPIC-039B rà và owner trả lời các câu hỏi.

**Mốc đo (Fact, đo của người viết 2026-12-03, máy phiên làm việc cloud 4 lõi, không phải máy owner).** Dựng `VP-025_vi` (5 cảnh, 1632 khung, 24 khung/giây, 1080p, `--quality final`) hai lần: 168,3 s và 162,1 s cả lần; "render and encode" 159,8 s và 157,0 s, tức khoảng 97% lần dựng. Mã hóa riêng khoảng 52 s, vẽ khoảng 105 s chạy chung 4 lõi (một tiến trình ước 297,7 s). Mốc độ dài của năm cảnh (khung): 288, 288, 288, 336, 432. Hồ sơ theo lớp và theo hàm: S1 §S1-1.

## 2. Vấn đề, tiêu chí, giải pháp, phương án

### 2.1 Vấn đề (PRB)
| ID | Vấn đề | Gốc | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| PRB-1 | Sửa một cảnh buộc vẽ lại và mã hóa cả video | Đơn vị đệm nhỏ nhất là cả dự án (`build-manifest.json` chỉ nói "có đổi" hay không) | Thời gian của owner (C3), mỗi lần xem lại một cảnh |
| PRB-2 | Tệp cảnh khó cho AI viết đúng | Hiệu ứng gọi bằng số, hai hệ đơn vị, mặc định lặp, tầng ý định `shots` không ai dùng | Lỗi dựng, thời gian sửa; trái D-196 §10 |
| PRB-3 | Đổi lời đọc làm lệch mọi mốc | Mốc ghi bằng giây | Mọi cảnh có chữ hay chuyển động theo lời |
| PRB-4 | Vẽ chậm ở vài chỗ (số đo trên VP-025_vi, có 3 lớp `transparent`; `Affine.warp` chỉ chạy cho lớp trong suốt, lớp mờ đục đi qua `CvCubicSampler`; hồ sơ lấy bằng `video-bench` mức `sample` một tiến trình, áp lên lần dựng `final` là giả định) | `Affine.warp` của Pillow 142 đến 148 ms mỗi lần (34% hồ sơ), làm mờ Pillow 51 ms (15%) | Thời gian dựng (S1) |

### 2.2 Tiêu chí (CR)
| ID | Tiêu chí | Đích và cách đo | Cho |
| :--- | :--- | :--- | :--- |
| CR-1 | Sửa 1 trong 5 cảnh dựng nhanh hơn rõ | e.g. dưới 60% thời gian dựng toàn bộ cùng thời điểm với cảnh không có bản đồ; báo riêng cảnh bản đồ (đo trên `VP-025_vi` với `--quality final`, sau khi D xong); EPIC-039 README đặt e.g. dưới 30%, xem §2.4 | PRB-1 |
| CR-2 | Dựng từng phần bằng dựng toàn bộ | Băm từng khung (byte RGB thô, hoặc `-f framemd5` của tệp ra): bằng nhau 100% khung. Không so băm tệp: Matroska ghi UID ngẫu nhiên nên hai lần dựng toàn bộ cùng đầu vào cho md5 khác nhau (reviewer thử với ffmpeg; `-fflags +bitexact` làm giống hệt nhưng chưa dùng trong vidkit và đổi băm đầu ra hiện có) | PRB-1 |
| CR-3 | AI viết ít lỗi | Mỗi khái niệm một cách viết: một hệ đơn vị, hiệu ứng bằng tên, ít khóa lặp; số khóa mỗi cảnh giảm; mọi lỗi có `pointer` và `fix` | PRB-2 |
| CR-4 | Đổi lời đọc không lệch mốc | Mốc gắn câu hay từ; cảnh không đổi lời không phải dựng lại | PRB-3 |
| CR-5 | Chuyển video cũ không đổi hình | Lệnh chuyển; băm khung trước và sau bằng nhau | PRB-2 |
| CR-6 | Không thêm gói mới khi chưa đáng | Mỗi gói mới có số đo và phần trăm tiết kiệm cả lần dựng (vidkit-code-rules §5.7) | PRB-4 |

### 2.3 Giải pháp (SL) và đánh giá
**Đệm theo cảnh.**
| ID | Cách | CR-1 | CR-2 | Ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| SL-01 | Đệm khung không mất dữ liệu cho từng cảnh (ffv1 trong `build/cache/scenes/`), ghép rồi mã hóa cuối như cũ | 🟡 bỏ vẽ, giữ mã hóa 52 s | ✅ khung giải mã bằng nhau | Cỡ tệp lớn (ước vài GB), cần trần và dọn |
| SL-02 | Đệm đoạn đã mã hóa theo cấu hình cuối, ghép bằng `-c copy` | ✅ bỏ cả vẽ và mã hóa | ❌ khung giải mã khác bản mã hóa một mạch (không tham chiếu qua ranh giới, tốc độ bit); chất lượng và phụ đề cần xét riêng | Biến thể sau, khi mã hóa thành nút cổ chai |
| SL-03 | Chỉ vẽ lại cảnh đổi, giữ nguyên mọi thứ còn lại, không đệm đĩa (chạy trong một lần) | ❌ không giữ giữa các lần | — | Không giải quyết PRB-1 |
| SL-04 | Thay đệm bằng chất lượng thấp khi xem (`--quality sample`) | ✅ nhanh, nhưng không phải bản cuối | — | Đã có; không thay được bản cuối |

**Cú pháp cảnh.**
| ID | Cách | CR-3 | CR-5 | Ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| SL-05 | Giữ `layers` nhưng thêm tên hiệu ứng, một hệ đơn vị, mặc định ở gói, `comment` đã có | ✅ | ✅ chuyển tự động | Đổi ít, rủi ro thấp |
| SL-06 | Dùng `shots` làm mặc định và chuyển từ `layers` | ✅ tốt nhất cho AI | 🟡 chỉ chuyển được mẫu nhận ra; phần còn lại giữ `layers` | Đã có bộ mở rộng (EPIC-035) |
| SL-07 | Thay JSON bằng ngôn ngữ khác (YAML, Python) | 🟡 | ❌ chuyển cả 1734 chỗ | Không có lợi đo được; bỏ |

**Mốc thời gian.**
| ID | Cách | CR-4 | Ghi chú |
| :--- | :--- | :--- | :--- |
| SL-08 | Mốc theo câu và từ của lời đọc đã căn (`s3`, `w:làng`) cộng độ lệch | ✅ | Bộ căn từ đã có (`WordSceneAligner`) |
| SL-09 | Giữ giây nhưng thêm công cụ lệch hàng loạt khi đổi giọng | 🟡 | Không gắn với nội dung |

**Lớp nền (kết quả S1).**
| ID | Cách | CR-6 | Ghi chú |
| :--- | :--- | :--- | :--- |
| SL-10 | OpenCV cho `Affine.warp` (đã duyệt) và làm mờ (chưa hỏi owner) | ✅ đã có trong extra `motion` | 6 đến 10 lần nhanh hơn; hình đổi nhẹ (Q-054) |
| SL-11 | Skia thay Pillow ở cổng `Canvas` | ❌ làm mờ cả khung chậm hơn OpenCV 9 lần; chữ, gradient không hơn | Bỏ |
| SL-12 | Đổi mô hình tách nền; đọc âm thanh bằng numpy | ❌ không hơn thấy được / tiết kiệm 0,23 s | Bỏ |

### 2.4 Phương án chọn (OPT)
| ID | Gồm | Đánh giá |
| :--- | :--- | :--- |
| OPT-A | SL-01 + SL-05 + SL-06 + SL-08 + SL-10 (phần `Affine.warp`; làm mờ chờ owner) | Chọn. Ước theo bảng ở dưới: sửa một cảnh không bản đồ khoảng 45% (hai cảnh liền khoảng 57%) lần dựng hôm nay khi chỉ có SL-01; cảnh bản đồ khoảng 61%; chưa có số sau OpenCV cho cảnh bản đồ vì VK-155 chưa đụng `MapPlate` |
| OPT-B | SL-02 thay SL-01 | Không chọn lúc này: không đạt CR-2; xem lại khi mã hóa còn là nút cổ chai sau OPT-A |
| OPT-C | Chỉ cú pháp, bỏ đệm và lớp nền | Không chọn: bỏ PRB-1 và PRB-4, hai việc owner đã chọn |

**Ước tính CR-1 (Assumption, tính từ mốc, chưa đo; EPIC-039D và EPIC-039I đo thật; sửa sau hai lần rà).** Mẫu số: "render and encode" 157 s (trộn âm 3 s ghi riêng, không vào tử số lẫn mẫu số). v1 dựng lại cảnh k **và cảnh k+1** (VK-146), nên tính cho cặp. Chi phí vẽ chia theo khung, trừ `MapPlate` chiếm 41% thời gian vẽ trong cảnh bản đồ; cảnh nào của VP-025_vi có `MapPlate` do EPIC-039D xác nhận (TODO → Implement phase). Mỗi cảnh không bản đồ 288 khung (17,6%): vẽ khoảng 18,5 s; cảnh bản đồ khoảng 43 s; mã hóa 52 s luôn chạy lại.
| Ca | Vẽ | Mã hóa | Tổng | Trên 157 s |
| :--- | :--- | :--- | :--- | :--- |
| Một cảnh không bản đồ 288 khung, không có cảnh k+1 (ca giả định; cảnh cuối thật có 432 khung) | 18,5 s | 52 s | 70,5 s | 45% |
| Hai cảnh liền 288 khung, không bản đồ | 37 s | 52 s | 89 s | 57% |
| Cảnh k không bản đồ, k+1 là bản đồ | 61,5 s | 52 s | 113,5 s | 72% |
| Cảnh bản đồ, không có cảnh k+1 | 43 s | 52 s | 95 s | 61% |
Hai hàng có bản đồ là **cận dưới** (chỉ cộng `MapPlate`, bỏ phần vẽ còn lại của chính cảnh). Cặp liền xấu nhất theo độ dài thật (336 và 432 khung, nếu đều không bản đồ) khoảng 21,6 + 27,8 + 52 = 101,4 s, tức 65%, vượt ngưỡng CR-1: EPIC-039D lập bảng từng cảnh SC-1 đến SC-5 khi xác nhận cảnh nào có `MapPlate`. Chưa tính chi phí ghi ffv1 ở lần dựng đầu và đọc lại đệm (chưa đo; lần dựng đầu có bật đệm chậm hơn hôm nay). Chỉ với OpenCV cho `Affine.warp` (đã duyệt, Q-054) vẽ giảm khoảng 30% (34% hồ sơ nhân 90%): hai cảnh liền không bản đồ còn khoảng 26 + 52 = 78 s (50%); làm mờ bằng OpenCV (chưa hỏi owner, SL-10 phần làm mờ) giảm thêm vài điểm phần trăm, chưa tính vào số nào. Mục tiêu "dưới 30%" của EPIC-039 README chỉ đạt được với SL-02 (OPT-B); owner có thể muốn OPT-B sau. CR-1 vì vậy đặt e.g. dưới 60% cho một hoặc hai cảnh không bản đồ, báo riêng các ca có bản đồ.

### 3.1 Đệm theo cảnh (VK-145 đến VK-148)
- **Đơn vị.** Một cảnh là một `Slot` của `SequentialScene` (khung đầu, số khung). `ParallelSceneRenderer` đã vẽ theo khoảng khung nên chỉ cần vẽ khoảng của cảnh đổi.
- **Dấu vân tay của cảnh (VK-145)** là băm của **cảnh đã dựng** (không phải JSON thô: giây của mốc `say`/`plus` chỉ giải khi tạo lớp, và `shots` mở qua `IntentExpander`), cộng các đầu vào ngoài cảnh. Gồm: lớp đã dựng và tham số của chúng (hạt giống ngẫu nhiên nằm trong tham số lớp); **độ dài khung của cảnh** (số khung đổi ±1 khi lời cảnh trước đổi một lượng không nguyên khung, vì `CumulativeBoundary` làm tròn từng mốc: đó là đổi thật, nên test "cảnh khác đổi lời không đổi dấu vân tay" chỉ áp cho cảnh giữ nguyên số khung); **không** dùng thời điểm bắt đầu tuyệt đối **và không dùng pha dưới khung**: `SequentialScene.frame` gọi cảnh con ở giây cục bộ `(i − slot.start)/fps`, nên pha không vào điểm ảnh, và `CumulativeBoundary` làm tròn từng mốc nên pha của cảnh sau đổi khi lời cảnh trước đổi (dùng pha sẽ làm sửa một cảnh đổi dấu vân tay các cảnh sau). Giây tuyệt đối chỉ vào khung qua `sound_start` của lớp `react` (`envelope_motion.py`): bị loại khỏi phần băm tham số lớp; cảnh có `react` băm **lát đường bao** `env.at(sound_start + t)` trên khung mở rộng của cảnh (slot cộng `Join.frames`, vì cảnh còn vẽ qua vùng chuyển sang cảnh kế). Mọi giây được làm tròn (ví dụ đến micro giây) trước khi băm để sai số số thực không đổi băm; **phụ đề**: cue SRT chồng lên cảnh (chữ và thời điểm), cờ `burned` từ `delivery.plan` và kiểu chữ (`pack.subtitles`, `subtitle_override`), vì `SubtitleLayer` là một lớp bên trong từng cảnh (`project_scene_builder.py`) và phụ đề đốt nằm trong khung đệm; **`react`**: đường bao chuẩn hóa theo phân vị 98 của **cả tệp** (`wave_envelope_analyst.py` `_reference`; dưới 50 hop dùng giá trị lớn nhất), cho cả đường bao `voice` và `music` (`react.to: "music"` cho nhạc điều khiển khung, `project_scene_builder.py`); cảnh dùng `react` băm giá trị tham chiếu, `hop` và lát đã chuẩn hóa của đường bao nó đọc; SFX không vào khung, không băm; nhạc chỉ vào khi có `react.to: "music"`; các bảng cấp video ngoài JSON cảnh (`pictures`, `picture_tones`, `clips`, `motions`, `subjects`, `source_size`, `join`, `look`, `phrases`, `tail`); gói ngách, theme và mặc định sau gộp; byte của ảnh, clip, phông, đường bám và bản proxy footage; dữ liệu bản đồ Natural Earth (băm bộ dữ liệu, hoặc cho phép bản sao trong thư mục dự án, nếu không cảnh `MapPlate` luôn tắt đệm); tham số Remotion và khóa bộ đệm motion; **lớp bộ chọn** (sampler, blender, canvas, bộ vẽ chữ) cùng phiên bản Pillow, OpenCV, FreeType, numpy và ffmpeg; phiên bản vidkit, khổ hình, tốc độ khung, chất lượng. Khóa `comment` không vào dấu vân tay (VK-152).
- **Chuyển cảnh vắt qua ranh giới (VK-146).** Khung trong vùng `Join` đầu cảnh k trộn cảnh k−1 với cảnh k (`sequential_scene.py`); cảnh k−1 không phụ thuộc cảnh k. Dấu vân tay của cảnh k thêm **dấu vân tay riêng** của cảnh k−1 (không đệ quy: không gồm phần `Join` của chính k−1, nếu không sửa cảnh 1 đổi mọi cảnh sau) khi có `Join` ở đầu cảnh k, độ dài vùng chuyển, `Join.transition`, easing và lớp blender. Sửa cảnh k buộc dựng lại cảnh k và cảnh k+1 (tối đa 2 cảnh). v1 dựng lại cả cảnh k+1; đoạn đệm riêng cho vùng chuyển là biến thể sau.
- **Đoạn đệm (VK-147).** Khung lưu không mất dữ liệu (ffv1 trong `.mkv`, một tệp mỗi cảnh, tên là dấu vân tay) ở `build/cache/scenes/`; phụ đề đốt đã nằm trong khung đệm (xem VK-145); mã hóa cuối chạy một mạch trên các khung ghép nên các khung giải mã bằng dựng toàn bộ. Ghi ffv1 và đọc lại cùng ghim `-pix_fmt`. Âm thanh trộn cả video như cũ (khoảng 3 s), không đệm.
- **Quản lý (VK-148).** Đệm nằm trong `build/` (đã bỏ khỏi Git, D-028); trần dung lượng mặc định ghi ở hồ sơ của dự án (e.g. 8 GB, TODO → Implement phase: EPIC-039D đo cỡ ffv1 thật trên VP-025_vi rồi chốt), bỏ đoạn lâu không dùng nhất trước; lệnh dọn đệm; lệnh `--no-scene-cache` luôn dựng lại cả video.
- **Kiểm (CR-2).** Cờ `video-build --verify-scene-cache` dựng toàn bộ và so băm từng khung (byte RGB thô hoặc `-f framemd5`) với bản ghép từ đệm; test tích hợp trên dự án nhỏ sửa từng cảnh một và so băm khung; không so băm tệp ra.
- **Chỗ không đệm.** Cảnh có lớp không băm được (ví dụ nguồn ngoài không có bản sao trong thư mục dự án) tự tắt đệm cho cảnh đó và báo lý do; không đoán.

**Ghi chú cài đặt (EPIC-039D, 2026-12-03).** Cài đặt lệch thiết kế ở hai điểm, cả hai nằm trong cùng cổng: dấu vân tay do `ReflectiveFingerprinter` đi qua thuộc tính của đối tượng (không có `fingerprint()` riêng từng lớp; hàm vô danh hay đối tượng không đọc được thì cảnh đó tự không vào đệm); thư mục chỉ băm theo tên. Số đo thật khi sửa một cảnh không bản đồ là 76% mốc, không phải 45% của §2.4, vì đọc ffv1 và mã hóa cuối vẫn tốn; chi tiết ở `Tasks/epics/EPIC-039_vidkit-scene-cache-syntax-infra/incomplete/EPIC-039D_scene-cache.md`.

### 3.2 Cú pháp cảnh (VK-149 đến VK-154)
- **Tên hiệu ứng (VK-149).** Mỗi hiệu ứng có tên kebab-case **khai báo trong mã đăng ký ở `project`** (không sinh từ Markdown khi chạy: AD-6, VK-98), và test so tên với cột "Tên" của `docs/fx/README.md`; tên không va với tên đã có (`group`, `adjust`, `effect`, `warp`, `particles`, `null`); `"fx"` nhận cả tên lẫn `FX-nn` (mã vĩnh viễn vẫn đúng, không gãy tệp cũ); bảng danh mục là nguồn duy nhất, test khóa tên với `FX-nn`. Lệnh chuyển đổi viết lại `FX-nn` thành tên; lint nhẹ nhắc dùng tên.
- **Một hệ đơn vị (VK-150).** Vị trí và cỡ khung dùng tỉ lệ khung hình; cỡ chữ giữ đơn vị tham chiếu của `Theme` (đã tự co theo khổ), và vài khóa khoảng cách (`parent_offset`, `blur_max`) vẫn là pixel tham chiếu: "một hệ" nghĩa là mỗi khóa có **một** đơn vị ghi ở `KeySpec` (trường đơn vị mới, hiện chưa có). `x`, `y` hiện nhận "tỉ lệ hoặc pixel", nên cần quy tắc phân biệt giá trị cũ (ví dụ giá trị lớn hơn 1) trước khi viết lệnh chuyển; khóa pixel cũ vẫn đọc được và lint báo. Cần owner: Q-051.
- **Mặc định ở gói (VK-154).** Mở rộng `pack.defaults` (VK-144, nằm ở khóa `pack` của tệp cảnh; mặc định theo gói ngách là chỗ khác, EPIC-039E chốt một nơi gộp): mặc định của từng hiệu ứng (cỡ chữ, `edge`, `panel`, vị trí thẻ nguồn) nằm ở gói ngách và được gộp trước khi kiểm khóa; cảnh chỉ viết khác biệt. Không đặt mặc định trong `core`, `scene`, `fx` (vidkit-code-rules §10.2).
- **`shots` làm mặc định (VK-153).** Cảnh mới viết bằng `shots`; lệnh `video-scenes-migrate` chuyển `layers` thành `shots` chỉ cho mẫu nhận ra được (ảnh nền cộng ảnh nổi, thẻ, dòng nguồn, bản đồ) và **chỉ giữ kết quả khi băm khung trước và sau bằng nhau**; phần còn lại giữ `layers` và được liệt kê. `layers` vẫn là lối thoát (D-196).
- **Ghi chú (VK-152).** Dùng khóa `comment` đã có ở ba cấp (`scene_keys.py`, `intent_keys.py`), không thêm `note` (thêm khóa trái CR-3); quy tắc mới chỉ là `comment` không vào dấu vân tay.
- **Mốc theo lời đọc (VK-151).** Đã có `{"say": cụm, "plus": x}` (`speech_moment_resolver.py`, qua bảng `phrases`, xử lý chéo ngôn ngữ). Thiết kế mở rộng cách này, không thêm cú pháp thứ hai: thêm neo `{"say": cụm, "end": true}` (cuối cụm) cho hai đầu của `span`; không dùng chỉ số câu `s3` (gãy khi chèn câu) hay `w:` (không qua `phrases`). Neo không giải được là lỗi có `pointer` và `fix`. Dấu vân tay dùng giây đã giải (nhờ băm cảnh đã dựng), nên cảnh có lời không đổi thì không dựng lại; phần lệch giây thật do đổi giọng vẫn thuộc cảnh đó.
- **Lớp nền (VK-155).** `Affine.warp` là phương thức tĩnh của kiểu giá trị `Affine`, gọi trực tiếp từ ba lớp `fx` (không có điểm tiêm), nên **không** đặt `try: import cv2` trong nó (trái vidkit-code-rules §2.2, §2.5 và đổi pixel theo máy). Thiết kế: một cổng trừu tượng cho việc làm méo ảnh (mở rộng `ImageSampler` hoặc cổng mới ở `core`), cài đặt Pillow và OpenCV, chọn bởi `project` cùng cơ chế `accel`; `final` dùng OpenCV như `CvCubicSampler` (D-146). Làm mờ bằng `cv2.GaussianBlur` chưa có VK và chưa hỏi owner: bán kính Pillow và sigma OpenCV khác nghĩa, pixel đổi nhiều hơn; để EPIC-039H đo rồi hỏi riêng. Phải qua owner (Q-054) vì hình đổi nhẹ và ảnh vàng ghi lại.

### 3.2b Mô-đun và cổng (theo SAD §4, AD-4)
Lấy tham số để băm: `Layer` hiện chỉ có `kind`, `span`, `source`, `text`, `draw`; lớp giữ ảnh PIL, `LazyEnvelope` và hàm đóng nên băm `pickle` hay `repr` không ổn định. Thêm phương thức `Layer.fingerprint()` **không trừu tượng**, cài đặt mặc định trả "không băm được" (cảnh của lớp đó tắt đệm và báo lý do); các lớp `fx` cài băm thật, có test hợp đồng chạy trên mọi lớp đăng ký (VK-47, VK-14) buộc mọi lớp `fx` có băm thật; EPIC-039D đếm số lớp thật (phép đếm thô của người rà: 19, chưa chắc).
Cổng là lớp trừu tượng ở `contracts/`, tiêm qua hàm khởi tạo, nối ở `project`: băm cảnh (`SceneFingerprinter`, `scene`, thuần), kho đoạn đệm (`SceneSegmentStore`, khai báo ở `render`, cài ở `media` vì ffmpeg chỉ đi qua `media`), bộ ghi và đọc ffv1 (`media`), làm méo ảnh (§3.2). Dùng lại `SceneSlice` (`scene/impl/scene_slice.py`, VK-59) cho khoảng khung của một cảnh; `ParallelSceneRenderer._raw` hiện luôn chạy từ 0 đến hết, nên cần một lối vào theo khoảng (mỗi cảnh một pool `spawn` sẽ pickle lại cả cảnh: dùng một pool cho các cảnh đổi). Cập nhật SAD và Vocabulary §4 ("dấu vân tay", "đệm theo cảnh") cùng commit với mã (vidkit-code-rules §6, §8.2). Đệm có đầu ra đọc được bằng máy: báo trúng, trượt và lý do trong `--json` (§10.3).

### 3.3 Kế hoạch chuyển đổi
1. D: đệm theo cảnh, mặc định tắt cho tới khi `--verify-scene-cache` xanh trên các video thật, rồi bật mặc định.
2. E: tên, một hệ đơn vị, `comment`, mặc định ở gói; đọc được cả cách cũ; lệnh chuyển có cờ `--check` trước khi ghi.
3. F: neo theo lời; G: `shots` mặc định và `video-scenes-migrate`.
4. Chuyển video: chỉ video **đang làm**; video owner đã duyệt giữ nguyên tệp cho tới khi owner đồng ý chuyển (Q-052), và đã chuyển thì băm khung bằng nhau (CR-5).
5. H (nếu owner duyệt Q-054) rồi I: đo lại cả lần dựng và so với bảng ước ở §2.4.

## 4. Quyết định của owner (SRC-548, 2026-12-03)
🟢 *"51 ok. 52 doi 1 video ngan  gan nhat de kiem tra di. 53 doi ten het luon nhe. 54  duyet."*
| ID | Quyết định | Hệ quả cho thiết kế |
| :--- | :--- | :--- |
| Q-051 | Tỉ lệ khung hình là hệ đơn vị của tệp cảnh | VK-150 như §3.2 |
| Q-052 | Chuyển thử **một video ngắn gần nhất**, không chuyển hàng loạt | EPIC-039G chọn video đó và kiểm băm khung bằng nhau; các video đã duyệt khác giữ nguyên |
| Q-053 | Đổi `FX-nn` thành tên **ở mọi nơi**, kể cả tài liệu kênh và niche | EPIC-039E thêm bước đổi tài liệu bằng lệnh chuyển (có `--check`); mã `FX-nn` vẫn đọc được trong tệp cảnh; guard giữ liên kết |
| Q-054 | Duyệt OpenCV cho làm méo ảnh | EPIC-039H mở; ảnh vàng ghi lại có lý do |

## 5. Giới hạn
- Nhãn: mọi số đo ở §1, §2.1 và §2.3 là **Fact của người đo, mức L2, 2 lần dựng trên một máy phiên** (không có SRC riêng; bằng chứng là S1); số "6 đến 10 lần" là cận trên (chưa tính chuyển Pillow sang numpy); "1734 chỗ `FX-nn`" là đếm trên `Docs/` ngày 2026-12-03; cỡ ffv1 chưa đo (1632 khung RGB thô khoảng 10,2 GB; trần "e.g. 8 GB" chỉ đúng nếu ffv1 nén tốt hơn khoảng 21%: đo ở EPIC-039D trước khi chọn).
- Mọi số đo ở máy phiên làm việc, không phải máy owner; ước tính ở §2.4 chưa đo cả lần dựng.
- Cỡ tệp đệm ffv1 chưa đo (TODO → Implement phase, EPIC-039D). Nếu quá lớn, xét lại SL-02 hoặc đệm theo nén khác.
- Giấy phép của mô hình tách nền chưa kiểm (S1 §S1-4); không ảnh hưởng quyết định này vì không đề xuất đổi.
- Bản này đã rà trong ngữ cảnh mới ở EPIC-039B (§7), độc lập về ngữ cảnh, không độc lập về mô hình.

## 6. Tác động ngược
- Dòng `VK-145` đến `VK-155` ở `tools/vidkit/docs/SPEC.md` (mức `S` cho tới khi D đến H nâng lên `B`); `VK-33` dẫn tới các dòng này.
- C3 (14 giờ mỗi tuần): đệm theo cảnh giảm thời gian chờ mỗi lần sửa.

## 7. Nhật ký rà (EPIC-039B, 2026-12-03)
Người rà: một tác tử Sonnet, ngữ cảnh mới, chỉ đọc SPEC, SAD, quy tắc, D-205 và S1, kiểm lại với mã. **Độc lập về ngữ cảnh, không độc lập về mô hình.** Trạng thái: tất cả lỗi chặn đã sửa ở bản này; cần rà lại bản sửa trước khi mở EPIC-039D.

| Mức | Phát hiện | Xử lý |
| :--- | :--- | :--- |
| Chặn | B1: phụ đề là một lớp trong từng cảnh, dấu vân tay thiếu cue, `burned`, kiểu chữ | Sửa §3.1 VK-145 |
| Chặn | B2: `react` chuẩn hóa theo cả tệp giọng | Sửa §3.1: thêm giá trị tham chiếu toàn cục và `hop` |
| Chặn | B3: "bắt đầu tuyệt đối" làm hỏng test VK-146, VK-151 | Thay bằng pha dưới khung và độ dài khung |
| Chặn | B4: băm tệp mp4/mkv không ổn định (UID Matroska) | CR-2 và test VK-147 đổi sang băm khung |
| Cần sửa | N1 hướng của `Join` (tối đa 2 cảnh); N2 ước tính CR-1 theo cảnh, cảnh bản đồ 63%, chi phí đệm; N3 phạm vi của số đo S1; N4 đầu vào còn thiếu; N5 mô-đun, cổng, băm cảnh đã dựng, SAD và Vocabulary; N6 dùng `say` và `comment` sẵn có, tên khai báo ở mã, mặc định ở `pack`, đơn vị theo khóa; N7 cổng cho `Affine.warp`; N8 nhãn | Sửa §2, §3, §5; S1 và Q-054 chỉnh theo N3 |
| Nhỏ | ghim `-pix_fmt` ffv1; băm byte RGB thô; trần dung lượng theo chất lượng; đầu ra đọc được bằng máy (§10.3) | Ghi ở §3.1 và §3.2b; trần theo chất lượng do EPIC-039D |

**Rà lần 2 (2026-12-03, tác tử Sonnet mới, kiểm lại bản sửa):** B1 và N1 đúng; B2, B3, B4 chỉ sửa một phần; thêm lỗi chặn BL-1 đến BL-4 và NF-1 đến NF-5. Đã sửa: bỏ pha dưới khung khỏi khóa (giây cục bộ, chỉ cảnh `react` băm lát đường bao), đường bao `music` và làm tròn giây (BL-1, BL-2, NF-2); dòng "so băm tệp ra" (BL-3); bảng CR-1 cho cặp k và k+1 (BL-4, NF-4); `Layer.fingerprint()` (NF-1); dấu vân tay k−1 không đệ quy và VK-33 (NF-3); chỉ mục (NF-5). Chờ lần rà nhanh để xác nhận trước khi đóng EPIC-039B.

**Rà lần 3 (2026-12-03, cùng tác tử, kiểm nhanh):** không còn lỗi chặn; bảng §2.4 tính lại đúng. Đã sửa: nhãn cảnh cuối và cận dưới của ca bản đồ, điều kiện "giữ nguyên số khung" của test, hợp đồng `Layer.fingerprint()` (mặc định "không băm được"), lát đường bao phủ `Join`, chỉ mục dòng bản ghi D-205. Phán quyết của người rà: EPIC-039D có thể bắt đầu sau các sửa này (nay đã sửa). Giới hạn: ba lần rà do cùng một loại tác tử (độc lập về ngữ cảnh, không độc lập về mô hình).

### EPIC-039I implementation review (2026-12-03)

Fixed in this continuation: B1 now fingerprints existing map input bytes and skips map scenes when required local datasets are absent; in-memory `MapSource` implementations can expose stable data. B2 hashes file bytes and directory members through the injected `FileFingerprintReader`. Motion scene fingerprints exclude mutable cache/LRU metadata while retaining request and resolved frame inputs. Verification deletes truncated or mismatching segments but preserves valid segments when FFmpeg itself is unavailable. OpenCV reduction premultiplies alpha and downsamples each axis independently without factor-sized padding. Migration/default resolution normalizes name/code aliases; invalid `fx` values produce a pointed diagnostic.

Targeted verification passed for the changed map, reader, renderer, warper and fingerprint tests (27 tests). Full suite is still running; the first pass exposed four existing temp-root assumptions in project tests and the architecture test caught the new VK-155 regressions before traceability entries were added. EPIC-039I remains open: owner choices and other findings in D-H are unresolved, and the full guard result must be recorded before completion.
