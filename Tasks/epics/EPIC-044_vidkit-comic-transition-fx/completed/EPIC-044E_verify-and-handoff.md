# EPIC-044E — API, ví dụ JSON và clip mẫu đã kiểm trên main

**Status:** ✅ Done (2026-12-09)\
**Task type:** Review\
**Reasoning demand:** Medium\
**Readiness:** Ready
**Risk:** 🟡\
**Size:** M\
**Source:** [EPIC-044](../README.md)\
**Epic:** [EPIC-044](../README.md)\
**Gate:** Validate\
**Depends on:** B, C, D

## 1. Context and problem

### 1.1 Context

Dùng mục tiêu và ràng buộc trong [Epic](../README.md). Xử lý đúng một phần bàn giao để kết quả có thể tái hiện độc lập.

### 1.2 Core problem

Chat dựng Pilot cần revision, schema và ví dụ đã chạy được từ đầu vào JSON.

### 1.3 Required inputs

| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [comic.md](../../../../tools/vidkit/docs/modules/comic.md) | §4.6 | Authoritative | contract 044A, 2026-12-09 |
| [Vidkit USAGE](../../../../tools/vidkit/docs/USAGE.md) | mục inset, che chỗ cắt, Recall | Reference | commit 3752e9e |

### 1.4 Scope

- **In-scope:** API, ví dụ JSON và clip mẫu đã kiểm trên main.
- **Out-of-scope:** Thay renderer hoặc mở rộng phạm vi ngoài các cue trong epic.
- **Invariants to preserve:** Tương thích mặc định của timeline cũ, artwork canon, giọng và khoảng học. Dùng project mẫu để kiểm; giao timeline production cho 044F.

## 2. Evaluation criteria

- **CR-1** Mỗi tiêu chí dưới đây có bằng chứng truy nguyên được theo revision và fixture hoặc baseline.

## 3. Acceptance criteria

- [x] 1. (CR-1) Checkout main có revision đã kiểm và các ví dụ JSON chạy được.
- [x] 2. (CR-1) Handoff ghi API thực tế, kết quả cũ/mới và clip A/B có âm phù hợp từng cue.

## 4. Approach

### 4.1 Selected solution

Dùng contract 044A, chạy qua đường JSON thông thường và kiểm từ bản render.

### 4.2 Execution plan

1. Từ checkout sạch của revision bàn giao, lint và render fixture 1080p qua CLI. Kiểm tương thích fixture cũ, chạy test theo module đã sửa, xem các clip và kiểm replay trên khung cỡ điện thoại.
2. Chốt bảng mapping từ cue đến chức năng đã kiểm, ví dụ JSON tại đường dẫn cụ thể, giới hạn/fallback, kết quả test và link clip có tiếng. Ghi revision hai bên có thể dùng. Hoàn thành bàn giao khi revision đã tích hợp vào main.
3. Nếu một ca lỗi, trả về contract liên quan. C/D có thể hoàn thành bằng fixture về khả năng hiện có và fallback với bằng chứng.

### 4.3 Conditional handling and stop conditions

Ghi rõ phần còn thiếu khi fixture/baseline không tái hiện được. Giữ phương án đang chạy cho cue bị ảnh hưởng và tiếp tục phần độc lập. Nếu thay đổi phải sửa contract, trả về 044A trước khi triển khai phần phụ thuộc.

## 5. Output

Revision main, báo cáo test và link MP4 1080p có thể mở.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| --- | --- | --- | --- | --- |
| 1 | `cd tools/vidkit && python3 run_tests.py --module comic fx project`, build ba fixture bằng `video-build`, xem khung | Đạt các mục §3 và có đầu vào chạy lại được | [Handoff.md](../../../../Docs/Evidence/EPIC-044/Handoff.md), ba clip `044E_*.mp4` 1080p có tiếng, `module comic fx project` xanh trên checkout sạch 3752e9e (2026-12-09) | Pass, sau khi sửa 1 lỗi tìm thấy (xem Notes) |
| 2 | Đọc [Handoff.md](../../../../Docs/Evidence/EPIC-044/Handoff.md): bảng cue, kết quả cũ/mới, giới hạn, ba clip `.mp4` mở được (`ffprobe`) | API thực tế, cũ/mới và clip có âm cho từng cue | Handoff.md; `ffprobe` 1920x1080, có luồng audio, 2026-12-09 | Pass (chất lượng hình chưa xét) |

- **Independent review:** Reviewer chạy lại fixture từ revision bàn giao.

## Notes (written when done)

- Kiểm từ checkout sạch (git worktree) của commit `3752e9e`: `module comic fx project` xanh (comic, fx 210, project 371). Dựng ba fixture bằng `video-build` làm lộ một lỗi thật: số thực làm `box offset` âm giữa lúc inset trượt. Đã sửa (`view_box` kẹp về 0), thêm `test_regression_vk175_cover_crop_never_has_a_negative_box_offset` (vào `KNOWN_DEFECTS`), dựng lại rồi mới xuất clip.
- Toàn bộ `run_tests.py --full` chạy trên main sau khi sửa. Hai test `test_pilot01_draft` đã đỏ sẵn trên main từ khi Pilot 01 đổi `timeline.json` (không do EPIC-044); đã đóng băng bản nháp 2026-12-04 thành fixture để test đo đúng thứ nó định đo.
- Bàn giao: [Handoff.md](../../../../Docs/Evidence/EPIC-044/Handoff.md) (cue đến chức năng, JSON, giới hạn).
- **Rà soát độc lập (2026-12-09, theo Owner yêu cầu):** agent mới, ngữ cảnh riêng, nhận SPEC, contract, quy tắc, diff và clip; cùng mô hình nên độc lập về ngữ cảnh, không về mô hình (code rules §7.2). Kết quả: 0 chặn. Đối chiếu pixel với `_draw_polygon_panel` cũ trên 60 ca ngẫu nhiên: 0 điểm khác. Hai mục cần sửa, đã sửa cùng commit kế: (1) panel cực lớn hoặc ngoài khung làm hết bộ nhớ, nay chỉ lấy mẫu phần trong khung (`fit_panel_content` nhận cỡ canvas); (2) contract nói `exit` thắng nhưng code cộng và nhân, nay `enter_seconds + exit_seconds` không quá độ dài lớp, nếu không `ComicError`. Mục nhỏ: ghi rõ khóa nào chỉ dùng ở `inset`; bỏ cấp phát thừa; sửa lời "ở mọi trạng thái" trong Handoff. Chưa đo: giật dưới điểm ảnh khi nội dung làm tròn nguyên còn mặt nạ thì mịn; clip mẫu 10 khung/giây không cho thấy peel 6 đến 10 khung ở 24 khung/giây.
- Clip mẫu 10 khung/giây, tông phẳng: kiểm cơ chế, không phải chất lượng hình.
