# EPIC-009Z — Xem skeleton cùng owner và quyết định đi tiếp từng mô-đun

**Status:** ✅ Done (2026-11-12)
**Source:** Owner, chat 2026-11-11: *"tui muốn build walking skeleton trước sau đó mới đi sau từng module"*
**Risk:** 🟢 — chỉ trình bày và ghi lại bài học
**Size:** S — demo, số đo, cập nhật tài liệu
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009Y

---

## 1. Context and problem

### 1.1 Context
Skeleton chạy xong thì cho owner xem tệp thật và số đo, rồi cập nhật SPEC, SAD và hợp đồng chung theo điều skeleton đã lộ ra, trước khi thiết kế từng mô-đun. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069, D-070, D-071.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Thiết kế mười mô-đun trên giấy có thể sai ở chỗ giao nhau mà không ai biết cho tới khi chạy | Ranh giới, cổng và kiểu dùng chung chưa từng được chạy xuyên suốt | R-14, C1, D-071 |
| PRB-2 | Dựng lại video bằng công cụ mới có thể làm hình lệch bản đang dùng | Không có lát cắt nhỏ để thử trước khi chuyển video thật | R-19, D-067 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Chạy xuyên suốt | Một lệnh dựng ra `.mp4` qua đủ mười mô-đun, ffprobe đúng khổ, fps, thời lượng | PRB-1 |
| CR-2 | Có test bốn tầng | Mỗi tầng có ít nhất một test xanh | PRB-1, PRB-2 |

## 3. Acceptance criteria
- [x] 1. Gửi owner tệp `.mp4` của skeleton, kết quả bốn tầng test, số đo của EPIC-009Y và sơ đồ lát cắt; ghi lời owner quyết đi tiếp hay đổi hướng (đổi phạm vi cần owner quyết).
- [x] 2. Danh sách điều skeleton làm lộ ra (cách đẩy khung ffmpeg, ranh giới `core` và `scene`, kiểu dùng chung còn thiếu) và cách xử lý; điều cần chọn giữa hai phương án thì có `D-nnn`.
- [x] 3. SPEC, SAD và CONTRACTS-lite được cập nhật theo điều đã học, cùng commit (quy tắc tài liệu 7a).
- [x] 4. Owner hoặc owner đã đồng ý bỏ qua việc chạy trên Windows: ghi trạng thái kiểm Windows (đã chạy, hay chưa kiểm); không viết là đã kiểm khi chưa chạy (hiến pháp bất biến 4). Phục vụ R-14, R-19 và C1.
- [x] 5. `python3 .github/scripts/check_docs.py` qua; Gantt và bảng của epic cập nhật.

## 4. Approach
Trình bày ngắn rồi nghe owner; không thêm tính năng mới ở task này.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/` | cập nhật SPEC, SAD, hợp đồng chung theo skeleton |
| `Docs/README.md` | ghi lời owner nếu có quyết định |

## 6. Verification
Kiểm bằng phản hồi của owner và `check_docs.py`. Chưa làm: Not done.

## Notes (written when done)
- **Owner xem skeleton:** owner tự dựng `out\skeleton.mp4` trên Windows (Python 3.12) bằng lệnh `build` và chạy `run_tests.py`: bốn tầng xanh (10, 42, 5, 3 ca), `check: OK`. Tôi không gửi tệp `.mp4` của Linux vì owner đã có tệp của chính mình.
- **Lời owner quyết đi tiếp:** chat 2026-11-12, *"Tiếp"* sau đề xuất đi tiếp EPIC-009A rồi từng mô-đun theo thứ tự `core`, `scene`, `media`, `render`, `fx`, `assets`, `qa`, `audio`, `project`, `niche`.
- **Điều skeleton lộ ra** (tám mục, xem Resume trước khi đóng): ffprobe có thể thiếu (D-073, VK-51); mũi tên bộ cài đặt đảo chiều theo cổng lớp trừu tượng (D-072); `Rect` và `ease` chưa cần; ống `rawvideo` chạy trên cả hai hệ điều hành (D-073); `Affine.warp` cần lấy trung bình khối; ảnh vàng dựng từ use case thật; `Composition` cần kiểm tra đầu vào; test kiến trúc cần bắt nhiều kiểu vi phạm.
- **Đã cập nhật:** SPEC v0.5 (VK-49, 50, 51), SAD (AD-4, AD-9, AD-10, mũi tên mới), SKELETON (§4b, §4c), quy tắc mã, D-072 và D-073.
- **Trạng thái Windows:** đã chạy cả bốn tầng và `build` trên Windows của owner; không viết "đã kiểm" cho phiên bản Python dưới 3.12 hay cho CI (chưa xem).
