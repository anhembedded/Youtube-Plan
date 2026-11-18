# EPIC-016F — Dựng song song nằm trong hợp đồng, và khung đi từ tiến trình con về rẻ hơn

**Status:** 🔵 Backlog
**Source:** Owner, chat 2026-11-17, ghi ở [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)
**Risk:** 🔴 — đa tiến trình trên hai hệ điều hành; lỗi ở đây là treo, rò bộ nhớ hoặc sai thứ tự khung
**Size:** L — `render`, một phần `core` và `media`, test tích hợp
**Epic:** [EPIC-016](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-016A](../completed/EPIC-016A_benchmark-command-and-baseline.md) (số đo phần chuyển khung), [EPIC-016E](../completed/EPIC-016E_image-patch-type.md) (bỏ `_shm_array`)

---

## 1. Context and problem

### 1.1 Context
`ParallelSceneRenderer` chạy được, nhưng dựa vào năm thứ nằm ngoài mọi hợp đồng: một biến toàn cục đổi được trong `core` (`_picture_reducer`), phần riêng của CPython (`shm._mmap`), trạng thái treo trên thuộc tính của một hàm, việc xóa bộ đệm bằng cách dò mọi đối tượng có thuộc tính tên `_cache` hay `_work` mỗi 300 khung, và một chỗ nuốt mọi lỗi. Về tốc độ: 3 tiến trình cho 2,44 lần; mỗi khung 6,2 MB về tiến trình cha bằng `pickle` rồi đi tiếp qua ống vào ffmpeg.

Đọc trước: [bản soát xét](../../../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md) `PRB-5`, `PRB-16` và mục 3.4; `modules/render.md`; [D-116](../../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md).

### 1.2 Core problems (PRB-n của bản soát xét)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-5 | Dựng song song dựa vào biến toàn cục, phần riêng của trình thông dịch và việc dò thuộc tính theo tên | Không có cổng cho việc chia sẻ ảnh giữa tiến trình và cho vòng đời của bộ đệm | O2, AC3 |
| PRB-16 | Dựng song song không dùng hết máy và chưa tỉ lệ với số tiến trình | Số tiến trình mặc định là một nửa số luồng; khung đi qua hai lần sao chép (về tiến trình cha, rồi vào ffmpeg); chưa đo phần của từng chặng | C3 |

## 2. Evaluation criteria (CR-n của bản soát xét)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-5 | Hợp đồng nói hết điều mã dựa vào | Biến toàn cục đổi được: 1 về 0; chỗ dùng phần riêng của thư viện chuẩn: 1 về 0; chỗ dò thuộc tính theo tên: 1 về 0; chỗ nuốt mọi lỗi: 1 về 0 | PRB-5 |
| CR-4 | Tốc độ được đo | Hệ số tăng tốc với 3 tiến trình trên dự án mốc: hôm nay 2,44; chỉ tiêu e.g. từ 2,7 trở lên, chốt sau EPIC-016A | PRB-16 |
| CR-1 | Hình không đổi | Khung dựng song song bằng hệt khung dựng một tiến trình (test hiện có) | PRB-5, PRB-16 |
| CR-6 | Chạy trên Linux và Windows | Test tích hợp dựng song song xanh trên Linux; một lần chạy trên máy Windows của owner ở EPIC-016N | PRB-5 |

## 3. Acceptance criteria
- [ ] 1. `core` không còn biến toàn cục đổi được: việc chia sẻ ảnh nguồn giữa các tiến trình do một cổng khai báo ở `render` lo và được tiêm vào; `Picture` là giá trị thuần. (CR-5; O2)
- [ ] 2. Không còn dùng thành phần riêng của thư viện chuẩn; bộ nhớ dùng chung chỉ qua giao diện công khai, chạy được với cách khởi tạo tiến trình của cả Linux và Windows. (CR-5, CR-6)
- [ ] 3. Vòng đời bộ đệm có khai báo: lớp và bộ lấy mẫu trả bộ nhớ đệm qua một cách có trong hợp đồng (không dò thuộc tính theo tên); đỉnh bộ nhớ của một tiến trình con khi dựng `VP-001_en` (2.175 khung) được đo trước và sau và không tăng. (CR-5; C3)
- [ ] 4. Không còn chỗ nuốt mọi lỗi: chia sẻ ảnh thất bại thì lùi về cách sao chép và báo lý do qua `Reporter`. (CR-5)
- [ ] 5. Phần thời gian của việc chuyển khung được đo bằng lệnh của EPIC-016A; nếu lớn hơn e.g. 10 % thời gian một khung thì thay bằng cách rẻ hơn (mục 4) và ghi số trước và sau; nếu không thì ghi "không đáng làm" kèm số. (CR-4; C3)
- [ ] 6. Số tiến trình mặc định được chọn lại từ dãy đo của EPIC-016A trên máy owner (hôm nay: một nửa số luồng, 6 trên máy 12 luồng); trong lúc vẽ, máy owner dùng từ e.g. 85 % CPU trở lên, và bộ nhớ không vượt mức máy có; quy tắc chọn và nguồn của nó ghi cạnh mã (D-076). (CR-4; C3)
- [ ] 7. `FfmpegEncoder` đọc luồng lỗi của ffmpeg trong lúc ghi khung; test hồi quy với một tiến trình giả in nhiều lỗi (bản soát xét mục 3.4). (CR-5)
- [ ] 8. Khung dựng song song bằng hệt khung dựng một tiến trình; bốn tầng test và `check_docs.py` xanh; `modules/render.md` cập nhật; rà soát độc lập thiết kế và mã (D-070). (CR-1; AC3)

## 4. Approach
Chia hai bước: (1) đưa mọi thứ vào hợp đồng mà không đổi cách chuyển khung; (2) đo rồi mới quyết cách chuyển khung.
- **OPT-A:** tiến trình con ghi khung vào một vùng nhớ dùng chung xoay vòng, tiến trình cha đọc và đẩy vào ffmpeg; bỏ một lần sao chép.
- **OPT-B:** mỗi tiến trình con tự mã hóa một đoạn, tiến trình cha nối các đoạn; mã hóa cũng được chạy song song, nhưng phải chứng minh chỗ nối không đổi hình và tệp vẫn qua mọi phép kiểm.
- **OPT-C:** giữ `pickle` nếu số đo cho thấy phần này nhỏ.

Chọn sau khi có số của tiêu chí 5; OPT-B đổi cách tạo tệp nên cần so khung của tệp ra trước và sau.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/render/contracts/`, `render/impl/` | Cổng chia sẻ ảnh, vòng đời bộ đệm, bộ dựng song song viết lại |
| `tools/vidkit/vidkit/core/models/types.py` | Bỏ `set_picture_reducer` |
| `tools/vidkit/vidkit/media/impl/ffmpeg_encoder.py` | Đọc luồng lỗi trong lúc ghi |
| `tools/vidkit/tests/`, `tools/vidkit/docs/modules/render.md` | Test và thiết kế |

## 6. Verification
Test kiến trúc đếm các số của CR-5; `test_render_parallel` xanh; đo hệ số tăng tốc và đỉnh bộ nhớ bằng lệnh của EPIC-016A trước và sau; `python3 tools/vidkit/run_tests.py`; `python3 .github/scripts/check_docs.py`. Chạy trên Windows: Not done cho đến EPIC-016N.

## Notes (written when done)
Chưa làm.
