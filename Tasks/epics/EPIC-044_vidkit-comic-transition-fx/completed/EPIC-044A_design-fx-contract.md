# EPIC-044A — Chốt contract FX và ca tái hiện

**Status:** ✅ Done (2026-12-09)\
**Task type:** Design\
**Reasoning demand:** High\
**Readiness:** Ready\
**Risk:** 🟡\
**Size:** M\
**Source:** [EPIC-044](../README.md)\
**Epic:** [EPIC-044](../README.md)\
**Gate:** Plan\
**Depends on:** —

## 1. Context and problem

### 1.1 Context

Dùng mục tiêu và ràng buộc trong [Epic](../README.md). Xử lý đúng một phần bàn giao để kết quả có thể tái hiện độc lập.

### 1.2 Core problem

Inset di chuyển trên crop theo canvas, trong khi các cue cần artwork bám bố cục panel.

### 1.3 Required inputs

| Input path | Section / Scope | Role | Baseline |
| --- | --- | --- | --- |
| [Storyboard](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md) | §5.7, TR-09, TR-20, TR-23, TR-24, TR-32 | Authoritative | Cue sheet v2.14 |
| [Timeline Pilot](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/timeline.dynamic-editing.v2.14-slow-holds.json) | Placement tại TR-20/TR-24 | Reference | v2.14 slow holds |
| [Vidkit USAGE](../../../../tools/vidkit/docs/USAGE.md) | Build, lint và kiểm frame qua CLI | Reference | CLI trong checkout bắt đầu task |
| [InsetPanelLayer](../../../../tools/vidkit/vidkit/comic/impl/inset_panel.py), [polygon panel](../../../../tools/vidkit/vidkit/comic/impl/polygon_panel.py) | Geometry, easing và `_draw_polygon_panel` | Reference | Ghim HEAD khi tái hiện |
| [Transitions FX](../../../../tools/vidkit/vidkit/fx/impl/transitions.py), [transition factories](../../../../tools/vidkit/vidkit/project/impl/transition_factories.py) | Wipe và wiring JSON | Reference | Ghim HEAD khi tái hiện |

### 1.4 Scope

- **In-scope:** Chốt contract FX và ca tái hiện bằng fixture riêng.
- **Out-of-scope:** Viết renderer, triển khai API hoặc sửa timeline production.
- **Invariants to preserve:** Tương thích mặc định của timeline cũ, artwork canon, giọng và khoảng học. Dùng project mẫu để kiểm và giao timeline production cho 044F.

## 2. Evaluation criteria

- **CR-1** Mỗi tiêu chí dưới đây có bằng chứng truy nguyên được theo revision và fixture hoặc baseline.

## 3. Acceptance criteria

- [x] 1. (CR-1) Có ca tái hiện inset và fixture legacy.
- [x] 2. (CR-1) Tên API, schema và tiêu chí quyết định C/D có thể kiểm bằng clip.

## 4. Approach

### 4.1 Selected solution

So hai phương án cho inset theo cùng fixture. Phương án A dùng placement cục bộ opt-in tại lớp comic hiện có. Phương án B cấu hình trên hệ canvas hiện tại. Chọn theo khả năng giữ focal point qua chuyển động, độ lặp lại qua JSON và kết quả legacy. Với C/D, kiểm cấu hình hiện có trước khi đặc tả API mới.

### 4.2 Execution plan

1. Dùng một ảnh thường để tái hiện crop lệch khi inset đi qua canvas và dùng một fixture JSON cũ để làm đối chứng. Ghi bằng chứng bằng frame từ render.
2. Chốt contract cho panel-local placement ở các trạng thái move, expand và collapse. Định nghĩa vị trí/crop/alpha, nội suy, thứ tự mask/viền và hành vi mặc định. Ghi schema, ví dụ JSON hợp lệ/lỗi và cách kiểm. Dùng đường dẫn wiring thực tế.
3. Chốt tiêu chí rẽ nhánh cho occlusion và Recall. Xác định ranh giới core/preset/project và input matte/foreground/cover cần thiết. Điền path, fixture và lệnh vào B/C/D trước khi chuyển Ready.

### 4.3 Conditional handling and stop conditions

Ghi rõ phần còn thiếu khi fixture/baseline không tái hiện được. Giữ phương án đang chạy cho cue bị ảnh hưởng và tiếp tục phần độc lập. Nếu thay đổi phải sửa contract, trả về 044A trước khi triển khai phần phụ thuộc.

## 5. Output

Dùng [module comic](../../../../tools/vidkit/docs/modules/comic.md) làm điểm vào cho contract và ghi kết quả repro trong báo cáo bàn giao kỹ thuật.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| --- | --- | --- | --- | --- |
| 1 | Lint project mẫu và xem frame đầu/giữa/cuối bằng `video-frame --at 0.05 0.25 0.9 --sheet` | Có ca lệch tái hiện được và mẫu đầu ra legacy | [Tờ khung](../../../../Docs/Evidence/EPIC-044/044A_inset-canvas-crop-repro.png) và [script tạo project](../../../../Docs/Evidence/EPIC-044/044A_inset-repro-make.py) (HEAD `82094a9`) | Đạt: chấm đỏ ở tâm ảnh gần như ra khỏi panel (chỉ lộ ở góc dưới trái lúc 0,9 s); đầu ra này là mẫu legacy cho regression ở 044B |
| 2 | Đối chiếu từng khóa với tiêu chí A/B của C/D | Contract đủ để triển khai B/C/D và có điều kiện fallback | [comic.md §4.6](../../../../tools/vidkit/docs/modules/comic.md) | Đạt: `VK-175` placement, `VK-176` mở/thu, tiêu chí rẽ nhánh C và D, lỗi và ranh giới đã ghi; B, C, D chuyển Ready |

- **Independent review:** Đối chiếu bằng fixture và contract trong 044E.

## Notes (written when done)

- Contract nằm ở `comic.md` §4.6 (không thêm file thiết kế riêng). Phương án chọn cho inset: placement cục bộ opt-in tại `InsetPanelLayer` (A), vì phương án B (cấu hình trên hệ canvas) không giữ được focal point khi panel đổi cỡ. Mặc định `placement: canvas` giữ nguyên từng điểm ảnh.
- C và D thử cấu hình sẵn có trước (keys/`comic-motion`, `diagonal_split` + `split_keys`); API mới chỉ khi fixture chỉ ra giới hạn.
- Chưa chạy `video-build --lint-only`: ca tái hiện chỉ cần khung, vì lint không nhìn được lệch crop.
