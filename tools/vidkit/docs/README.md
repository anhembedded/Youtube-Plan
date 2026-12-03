# vidkit — Mục lục tài liệu

Bộ công cụ dựng video dọc của dự án (D-067). Thuật ngữ thống nhất: [Vocabulary §4](../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit).

## At a glance
- **Việc của thư mục:** chỉ mục mọi tài liệu của vidkit và quan hệ giữa chúng.
- **Không làm:** chép nội dung các tài liệu; mỗi quy tắc, hợp đồng, quyết định chỉ có một nơi.
- **Giới hạn:** tài liệu thiết kế là tài liệu sống, cập nhật cùng mã (D-075).
- **Xong khi:** mọi tài liệu của vidkit có mặt ở bảng dưới.
- **Chờ:** không.
- **Tiếp theo:** thêm hàng khi có tài liệu mới (mỗi mô-đun một `modules/<mô-đun>.md`).

## 1. Tài liệu theo mức
| Mức | Tài liệu | Dùng để |
| :--- | :--- | :--- |
| Hướng dẫn từng bước | [TUTORIAL](TUTORIAL.md) | làm một video từ đầu đến cuối với dự án mẫu `examples/sample-video` (khoảng 20 giây) |
| Cách dùng | [USAGE](USAGE.md) | chạy một video từ đầu đến cuối, các lệnh, `project.json`, `pack.json`, `scenes.json`, lỗi thường gặp |
| Yêu cầu | [SPEC](SPEC.md) | yêu cầu `VK-nn` (tới `VK-161`), mốc M0 đến M5, ngoài phạm vi |
| Kiến trúc | [SAD](SAD.md) | kiểu kiến trúc, các mô-đun và chiều phụ thuộc, quyết định thiết kế AD-n |
| Quy ước chung | [CONTRACTS](CONTRACTS.md) | quy ước, mô hình thời gian, kiểu dùng chung, `Ctx`, cây lỗi, hợp đồng từng cổng, giản đồ |
| Bộ khung | [SKELETON](SKELETON.md) | lát cắt walking skeleton, phần thật và phần giả, kết quả chạy |
| Soát xét | [reviews/2026-11](reviews/2026-11_design-and-performance.md) | soát xét thiết kế và tốc độ: 17 vấn đề `PRB-n`, số đo, tiêu chí cho đợt tái cấu trúc (D-134) |
| Từng mô-đun | [modules/](modules/README.md) | thiết kế và hợp đồng của mô-đun, sơ đồ, kế hoạch test, bảng chuyển từ mã cũ |
| Thuật ngữ | [Vocabulary §4](../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit) | tên gọi thống nhất |

## 2. Quy tắc, quyết định và công việc
| Loại | Nơi |
| :--- | :--- |
| Quy tắc mã (SOLID, tiêm phụ thuộc, lớp trừu tượng, bố cục, bốn tầng test, rà soát độc lập) | [`vidkit-code-rules.md`](../../../.agents/rules/vidkit-code-rules.md) |
| Quyết định | [D-067](../../../Docs/Decisions/D-067_video-toolkit-vidkit-python.md) tool; [D-068](../../../Docs/Decisions/D-068_vidkit-architecture-layered-scene-graph.md) kiến trúc; [D-069](../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md) quy tắc mã; [D-070](../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md) rà soát; [D-071](../../../Docs/Decisions/D-071_vidkit-walking-skeleton-first.md) skeleton; [D-072](../../../Docs/Decisions/D-072_vidkit-abstract-by-default-and-layout.md) trừu tượng và bố cục; [D-073](../../../Docs/Decisions/D-073_vidkit-frames-by-pipe-and-probe-fallback.md) ống khung và đo tệp; [D-074](../../../Docs/Decisions/D-074_vidkit-common-contracts-v02.md) hợp đồng chung; [D-075](../../../Docs/Decisions/D-075_vidkit-design-and-code-together.md) thiết kế và mã cùng lúc |
| Công việc | [EPIC-009](../../../Tasks/epics/EPIC-009_vidkit-video-toolkit/README.md) (nền tảng); [EPIC-016](../../../Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/README.md) (tái cấu trúc, D-134) |
| Mã và test | `tools/vidkit/vidkit/` (mười mô-đun), `tools/vidkit/tests/` (bốn tầng), chạy `python run_tests.py --changed` cho thay đổi cục bộ hoặc `--module fx qa` để chọn mô-đun. Dùng `--full` để chạy cả bốn tầng và `--jobs N` để giới hạn tiến trình. `--changed` kèm bộ kiểm kiến trúc khi đổi mã, kiểm truy vết khi chỉ đổi test và test hợp đồng tương ứng khi đổi `SPEC.md`, `fx/KEYS.md` hoặc `fx/README.md`. Integration và regression dùng bộ kiểm chung. |

## 3. Cách đọc theo thứ tự
SPEC (cần gì) → SAD (chia thế nào) → CONTRACTS (nói chung thế nào) → SKELETON (đã chạy gì) → `modules/<mô-đun>.md` (chi tiết từng phần).
