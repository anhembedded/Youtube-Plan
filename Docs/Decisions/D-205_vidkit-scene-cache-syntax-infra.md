# D-205 — `vidkit`: dựng lại chỉ cảnh đã đổi, cú pháp cảnh cho AI, và cách thử lớp nền

**Scope:** [EPIC-039](../../Tasks/epics/EPIC-039_vidkit-scene-cache-syntax-infra/README.md)
**Date:** 2026-12-03
**Status:** Proposed
**Decided by:** Pending — [EPIC-039A](../../Tasks/epics/EPIC-039_vidkit-scene-cache-syntax-infra/completed/EPIC-039A_design-cache-syntax-infra.md) viết (2026-12-03), [EPIC-039B](../../Tasks/epics/EPIC-039_vidkit-scene-cache-syntax-infra/incomplete/EPIC-039B_review-design.md) rà; owner trả lời Q-051 đến Q-054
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
| PRB-4 | Vẽ chậm ở vài chỗ | `Affine.warp` của Pillow 142 đến 148 ms mỗi lần (34% hồ sơ), làm mờ Pillow 51 ms (15%) | Thời gian dựng (S1) |

### 2.2 Tiêu chí (CR)
| ID | Tiêu chí | Đích và cách đo | Cho |
| :--- | :--- | :--- | :--- |
| CR-1 | Sửa 1 trong 5 cảnh dựng nhanh hơn rõ | e.g. dưới 60% thời gian dựng toàn bộ cùng thời điểm (đo trên `VP-025_vi` với `--quality final`, sau khi D xong); EPIC-039 README đặt e.g. dưới 30%, xem §2.4 | PRB-1 |
| CR-2 | Dựng từng phần bằng dựng toàn bộ | Băm từng khung trước bước mã hóa: bằng nhau 100% khung và tệp ra giống từng byte khi cùng bộ mã hóa | PRB-1 |
| CR-3 | AI viết ít lỗi | Mỗi khái niệm một cách viết: một hệ đơn vị, hiệu ứng bằng tên, ít khóa lặp; số khóa mỗi cảnh giảm; mọi lỗi có `pointer` và `fix` | PRB-2 |
| CR-4 | Đổi lời đọc không lệch mốc | Mốc gắn câu hay từ; cảnh không đổi lời không phải dựng lại | PRB-3 |
| CR-5 | Chuyển video cũ không đổi hình | Lệnh chuyển; băm khung trước và sau bằng nhau | PRB-2 |
| CR-6 | Không thêm gói mới khi chưa đáng | Mỗi gói mới có số đo và phần trăm tiết kiệm cả lần dựng (vidkit-code-rules §5.7) | PRB-4 |

### 2.3 Giải pháp (SL) và đánh giá
**Đệm theo cảnh.**
| ID | Cách | CR-1 | CR-2 | Ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| SL-01 | Đệm khung không mất dữ liệu cho từng cảnh (ffv1 trong `build/cache/scenes/`), ghép rồi mã hóa cuối như cũ | 🟡 bỏ vẽ, giữ mã hóa 52 s | ✅ khung bằng nhau; tệp ra giống từng byte | Cỡ tệp lớn (ước vài GB), cần trần và dọn |
| SL-02 | Đệm đoạn đã mã hóa theo cấu hình cuối, ghép bằng `-c copy` | ✅ bỏ cả vẽ và mã hóa | ❌ tệp ra khác bản mã hóa một mạch (không tham chiếu qua ranh giới, tốc độ bit); chất lượng và phụ đề cần xét riêng | Biến thể sau, khi mã hóa thành nút cổ chai |
| SL-03 | Chỉ vẽ lại cảnh đổi, giữ nguyên mọi thứ còn lại, không đệm đĩa (chạy trong một lần) | ❌ không giữ giữa các lần | — | Không giải quyết PRB-1 |
| SL-04 | Thay đệm bằng chất lượng thấp khi xem (`--quality sample`) | ✅ nhanh, nhưng không phải bản cuối | — | Đã có; không thay được bản cuối |

**Cú pháp cảnh.**
| ID | Cách | CR-3 | CR-5 | Ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| SL-05 | Giữ `layers` nhưng thêm tên hiệu ứng, một hệ đơn vị, mặc định ở gói, `note` | ✅ | ✅ chuyển tự động | Đổi ít, rủi ro thấp |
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
| SL-10 | OpenCV cho `Affine.warp` và làm mờ | ✅ đã có trong extra `motion` | 6 đến 10 lần nhanh hơn; hình đổi nhẹ (Q-054) |
| SL-11 | Skia thay Pillow ở cổng `Canvas` | ❌ làm mờ cả khung chậm hơn OpenCV 9 lần; chữ, gradient không hơn | Bỏ |
| SL-12 | Đổi mô hình tách nền; đọc âm thanh bằng numpy | ❌ không hơn thấy được / tiết kiệm 0,23 s | Bỏ |

### 2.4 Phương án chọn (OPT)
| ID | Gồm | Đánh giá |
| :--- | :--- | :--- |
| OPT-A | SL-01 + SL-05 + SL-06 + SL-08 + SL-10 | Chọn. Sửa một cảnh ước còn khoảng 50% lần dựng toàn bộ hiện tại khi chỉ có SL-01; kết hợp SL-10 thì khoảng 41% của lần dựng hôm nay (ước, xem dưới) |
| OPT-B | SL-02 thay SL-01 | Không chọn lúc này: không đạt CR-2; xem lại khi mã hóa còn là nút cổ chai sau OPT-A |
| OPT-C | Chỉ cú pháp, bỏ đệm và lớp nền | Không chọn: bỏ PRB-1 và PRB-4, hai việc owner đã chọn |

**Ước tính CR-1 (Assumption, tính từ mốc, chưa đo; EPIC-039D và EPIC-039I đo thật).** Chi phí vẽ chia theo số khung (cảnh `MapPlate` đắt hơn, nên sửa cảnh có bản đồ tiết kiệm ít hơn). Sửa SC-1 (288 trên 1632 khung, 17,6%): vẽ 105 s giảm còn khoảng 18,5 s; mã hóa 52 s và trộn âm 3 s giữ nguyên; tổng khoảng 78 s trên 157 s, tức khoảng 50%. Sau khi SL-10 giảm vẽ khoảng 40% (S1-2): lần dựng toàn bộ khoảng 115 s, sửa một cảnh khoảng 65 s (57% của 115 s, 41% của 157 s hôm nay). Mục tiêu "dưới 30%" của EPIC-039 chỉ đạt được bằng SL-02 (OPT-B), nên CR-1 ở trên đặt dưới 60% và ghi rõ đánh đổi; owner có thể muốn OPT-B sau.

## 3. Thiết kế chọn

### 3.1 Đệm theo cảnh (VK-145 đến VK-148)
- **Đơn vị.** Một cảnh là một `Slot` của `SequentialScene` (khung đầu, số khung). `ParallelSceneRenderer` đã vẽ theo khoảng khung nên chỉ cần vẽ khoảng của cảnh đổi.
- **Dấu vân tay của cảnh (VK-145)** là băm của: nội dung JSON cảnh sau khi gộp `include`, `shots` đã mở và mặc định của gói; thời điểm bắt đầu tuyệt đối và độ dài (khung); các mốc theo lời đã giải ra giây; đoạn âm thanh của cảnh mà `react`, tiếng động hay nhạc đọc; gói ngách, theme và mặc định sau gộp; ảnh, clip, phông, bản proxy footage và đường bám mà cảnh dùng; tham số Remotion và khóa của bộ đệm motion; hạt giống ngẫu nhiên; mã bộ vẽ (lớp nền: Pillow hay OpenCV); phiên bản vidkit, khổ hình, tốc độ khung, mức chất lượng. Khóa `note` không vào dấu vân tay (VK-152).
- **Chuyển cảnh vắt qua ranh giới (VK-146).** Khung nằm trong vùng chuyển cảnh (`Join`) phụ thuộc cả hai cảnh kề nhau: dấu vân tay của cảnh có thêm dấu vân tay của cảnh kề ở phía có `Join`, và độ dài vùng chuyển. Một cảnh đổi buộc dựng lại chính nó và cảnh kề qua `Join` (tối đa 3 cảnh, nhưng thường chỉ vùng chuyển của cảnh kề, không cả cảnh).
- **Đoạn đệm (VK-147).** Khung lưu không mất dữ liệu (ffv1 trong `.mkv`, một tệp mỗi cảnh, tên là dấu vân tay) ở `build/cache/scenes/`; phụ đề đốt vào hình và mã hóa cuối vẫn chạy một mạch trên các khung ghép, nên tệp ra bằng dựng toàn bộ. Âm thanh trộn cả video như cũ (khoảng 3 s), không đệm.
- **Quản lý (VK-148).** Đệm nằm trong `build/` (đã bỏ khỏi Git, D-028); trần dung lượng mặc định ghi ở hồ sơ của dự án (e.g. 8 GB, TODO → Implement phase: EPIC-039D đo cỡ ffv1 thật trên VP-025_vi rồi chốt), bỏ đoạn lâu không dùng nhất trước; lệnh dọn đệm; lệnh `--no-scene-cache` luôn dựng lại cả video.
- **Kiểm (CR-2).** Cờ `video-build --verify-scene-cache` dựng toàn bộ và so băm từng khung với bản ghép từ đệm; test tích hợp trên dự án nhỏ sửa từng cảnh một và so băm tệp ra.
- **Chỗ không đệm.** Cảnh có lớp không băm được (ví dụ nguồn ngoài không có bản sao trong thư mục dự án) tự tắt đệm cho cảnh đó và báo lý do; không đoán.

### 3.2 Cú pháp cảnh (VK-149 đến VK-154)
- **Tên hiệu ứng (VK-149).** Mỗi hiệu ứng có tên kebab-case sinh từ cột "Tên" của `docs/fx/README.md` (ví dụ `info-card`, `source-tag`); `"fx"` nhận cả tên lẫn `FX-nn` (mã vĩnh viễn vẫn đúng, không gãy tệp cũ); bảng danh mục là nguồn duy nhất, test khóa tên với `FX-nn`. Lệnh chuyển đổi viết lại `FX-nn` thành tên; lint nhẹ nhắc dùng tên.
- **Một hệ đơn vị (VK-150).** Vị trí và cỡ khung dùng **tỉ lệ khung hình** (0 đến 1 theo chiều rộng và chiều cao); cỡ chữ giữ đơn vị tham chiếu của `Theme` (đã tự co theo khổ). Danh mục khóa (`KeySpec`) ghi đơn vị của từng khóa; khóa pixel cũ vẫn đọc được và lint báo, lệnh chuyển đổi đổi sang tỉ lệ. Lựa chọn này cần owner: Q-051.
- **Mặc định ở gói (VK-154).** Mở rộng `pack.defaults` (đã có ở VK-144): mặc định của từng hiệu ứng (cỡ chữ, `edge`, `panel`, vị trí thẻ nguồn) nằm ở gói ngách và được gộp trước khi kiểm khóa; cảnh chỉ viết khác biệt. Không đặt mặc định trong `core`, `scene`, `fx` (vidkit-code-rules §10.2).
- **`shots` làm mặc định (VK-153).** Cảnh mới viết bằng `shots`; lệnh `video-scenes-migrate` chuyển `layers` thành `shots` chỉ cho mẫu nhận ra được (ảnh nền cộng ảnh nổi, thẻ, dòng nguồn, bản đồ) và **chỉ giữ kết quả khi băm khung trước và sau bằng nhau**; phần còn lại giữ `layers` và được liệt kê. `layers` vẫn là lối thoát (D-196).
- **`note` (VK-152).** Khóa chú thích tự do cho cảnh và lớp, danh mục khóa ghi là bỏ qua khi dựng và khi băm dấu vân tay; cho AI để lại lý do ở đúng chỗ.
- **Mốc theo lời đọc (VK-151).** Hai đầu của `span` nhận số giây (như cũ), `"end"`, hoặc neo: `"s3"` (đầu câu thứ 3 của lời đọc cảnh), `"s3.end"`, `"w:làng"` (đầu từ khớp đầu tiên), cộng độ lệch `"s3+0.3"`. Neo giải ra giây từ bộ căn từ khi dựng; neo không giải được là lỗi có `pointer` và `fix` nêu câu hay từ gần nhất. Dấu vân tay (VK-145) dùng giây đã giải, nên cảnh có lời không đổi thì không dựng lại.
- **Lớp nền (VK-155).** `Affine.warp` dùng OpenCV khi có, nối với `CvCubicSampler`, và rơi về Pillow như hiện nay (cùng cơ chế `accel`); phải qua owner (Q-054) vì hình đổi nhẹ và ảnh vàng ghi lại.

### 3.3 Kế hoạch chuyển đổi
1. D: đệm theo cảnh, mặc định tắt cho tới khi `--verify-scene-cache` xanh trên các video thật, rồi bật mặc định.
2. E: tên, một hệ đơn vị, `note`, mặc định ở gói; đọc được cả cách cũ; lệnh chuyển có cờ `--check` trước khi ghi.
3. F: neo theo lời; G: `shots` mặc định và `video-scenes-migrate`.
4. Chuyển video: chỉ video **đang làm**; video owner đã duyệt giữ nguyên tệp cho tới khi owner đồng ý chuyển (Q-052), và đã chuyển thì băm khung bằng nhau (CR-5).
5. H (nếu owner duyệt Q-054) rồi I: đo lại cả lần dựng và so với bảng ước ở §2.4.

## 4. Câu hỏi mở cho owner
| ID | Câu hỏi | Khuyến nghị |
| :--- | :--- | :--- |
| [Q-051](../README.md#5-open-question-register) | Hệ đơn vị của tệp cảnh: tỉ lệ khung hay pixel tham chiếu | Tỉ lệ khung (đổi khổ dọc không hỏng) |
| [Q-052](../README.md#5-open-question-register) | Chuyển các video owner đã duyệt sang cách viết mới | Không, trừ video đang làm; chuyển khi owner muốn |
| [Q-053](../README.md#5-open-question-register) | Đổi `FX-nn` thành tên trong tài liệu kênh | Không đổi tài liệu cũ; chỉ tệp cảnh và tài liệu vidkit |
| [Q-054](../README.md#5-open-question-register) | Cho `Affine.warp` dùng OpenCV (hình đổi trung bình 0,2 đến 0,5 trên 255; ghi lại ảnh vàng) | Duyệt; không thêm gói mới |

## 5. Giới hạn
- Mọi số đo ở máy phiên làm việc, không phải máy owner; ước tính ở §2.4 chưa đo cả lần dựng.
- Cỡ tệp đệm ffv1 chưa đo (TODO → Implement phase, EPIC-039D). Nếu quá lớn, xét lại SL-02 hoặc đệm theo nén khác.
- Giấy phép của mô hình tách nền chưa kiểm (S1 §S1-4); không ảnh hưởng quyết định này vì không đề xuất đổi.
- Bản này rà trong ngữ cảnh mới ở EPIC-039B, độc lập về ngữ cảnh, không độc lập về mô hình.

## 6. Tác động ngược
- Dòng `VK-145` đến `VK-155` ở `tools/vidkit/docs/SPEC.md` (mức `S` cho tới khi D đến H nâng lên `B`); `VK-33` dẫn tới các dòng này.
- C3 (14 giờ mỗi tuần): đệm theo cảnh giảm thời gian chờ mỗi lần sửa.
