# EPIC-044F — Timeline Pilot 01 chạy bằng API đã bàn giao

**Status:** 🔵 Backlog\
**Task type:** Execution\
**Reasoning demand:** High\
**Readiness:** Blocked — chờ chat dựng Pilot (2026-12-09): register `VP-026_en` đang đỏ sẵn trước epic và Owner chưa có matte; xem Resume\
**Risk:** 🟡\
**Size:** M\
**Source:** [EPIC-044](../README.md)\
**Epic:** [EPIC-044](../README.md)\
**Gate:** Implement\
**Depends on:** [E](../completed/EPIC-044E_verify-and-handoff.md) (done)

## 1. Context and problem

### 1.1 Context

Dùng mục tiêu và ràng buộc trong [Epic](../README.md). Xử lý đúng một phần bàn giao để kết quả có thể tái hiện độc lập.

### 1.2 Core problem

Cần đưa API đã được kiểm vào bản dựng mà bản mốc và nhịp học vẫn có thể đối chiếu.

### 1.3 Required inputs

- **Authoritative** [Storyboard §5.7](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md), [Audio design](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06b_AUDIO_DESIGN.md), và giao phẩm 044E.
- **Reference** [Timeline v2.14 slow holds](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/timeline.dynamic-editing.v2.14-slow-holds.json) và [MP4 baseline](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/pacing-pass/dynamic-editing-v2.14/slow-review/pilot01-v214-holds-full-review.mp4). Ghim nguồn/phiên bản mới nhất khi bắt đầu nếu baseline đã đổi, rồi xác nhận cue và manifest để so A/B.

### 1.4 Scope

- **In-scope** Timeline Pilot 01 chạy bằng API đã bàn giao.
- **Out-of-scope** Thay renderer hoặc mở rộng phạm vi ngoài các cue trong epic.
- **Invariants to preserve** Tương thích mặc định của timeline cũ, artwork canon, giọng và khoảng học. Chỉ thao tác trên tài liệu và production candidate của Pilot.

## 2. Evaluation criteria

- **CR-1** Mỗi tiêu chí dưới đây có bằng chứng truy nguyên được theo revision và fixture hoặc baseline.

## 3. Acceptance criteria

- [ ] (CR-1) Candidate hoàn chỉnh, lint và render thành công; storyboard/âm thanh phản ánh những cue thực sự đổi.
- [ ] (CR-1) TR-20/TR-24 giữ đủ 3,00 s; nét mặt thông thoáng và thao tác nhìn rõ trên điện thoại.
- [ ] (CR-1) Cue được chọn sau A/B, giữ timing học và voice block. Có video và bằng chứng QC; chờ Owner chọn candidate trước khi thay bản mốc.

## 4. Approach

### 4.1 Selected solution

Dùng đúng API và các ví dụ 044E trên một bản candidate riêng.

### 4.2 Execution plan

1. Tạo candidate riêng. Migrate TR-20 và TR-24 sang API đã bàn giao, thay artwork đăng ký canvas chỉ ở cue có chất lượng tương đương hoặc tốt hơn. Giữ 3,00 s cho TR-20 và TR-24, ở TR-24 giữ 0,86 / 1,20 / 0,94 s theo ba trạng thái tay. Ô market nằm dưới mặt Cap; inset bỏ điện thoại đọc rõ đến lúc tay buông.
2. Áp dụng occlusion tại TR-09/TR-23 khi clip A/B tốt hơn cut theo âm và matte đúng trục. Áp dụng reveal TR-32 nếu đạt timing và độ đọc. TR-27/TR-35 chỉ dùng kỹ thuật đã kiểm và thật sự phục vụ chuyển phần.
3. Bảo toàn Opening D đã chốt, thoại và voice block, transcript/split attention, năm CK, thời gian đọc và tự đáp. Giữ mốc ổn định hiện hành Notebook/Listen/Recall/Your Turn, Summary 22 s và End Screen 12 s nếu baseline xác nhận. Chuyển động mới lấy thời gian từ cue chuyển tương ứng, giữ nguyên khoảng học.
4. Render đầy đủ có tiếng, xuất clip A/B và frame mỗi 0,5 s cho cue đổi. Xem chuyển động thật, kiểm trên cỡ điện thoại và kiểm cue âm. Ghi timeline/CLI version, QC và link render để Owner xem. Cập nhật trạng thái liên quan trong EPIC-042F để tránh hai bản timeline tiến song song.

### 4.3 Conditional handling and stop conditions

Ghi rõ phần còn thiếu khi fixture/baseline không tái hiện được. Giữ phương án đang chạy cho cue bị ảnh hưởng và tiếp tục phần độc lập. Nếu thay đổi phải sửa contract, trả về 044A trước khi triển khai phần phụ thuộc.

## 5. Output

Timeline candidate, video có tiếng, A/B, frame review 2 fps và kết quả QC trong hồ sơ Pilot.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| --- | --- | --- | --- | --- |
| CR-1 | `video-build --lint-only --json`, kiểm timeline trước/sau, `video-frame --info` với bước 0,5 s và xem/nghe cùng cue | Đạt các mục §3 và có đầu vào chạy lại được | Chờ thực thi | Chưa chạy |

- **Independent review** Owner xem và nghe candidate Pilot.

## Resume

- **Đã xong:** 044A–E trên main; bàn giao ở [Handoff.md](../../../../Docs/Evidence/EPIC-044/Handoff.md) (inset `placement: panel`, che chỗ cắt và Recall peel bằng lớp có sẵn, JSON ở `tools/vidkit/docs/USAGE.md`).
- **Kiểm tra 2026-12-09 (không đổi gì ở Pilot):** `video-check` trên `produce/VP-026_en` báo 56 vấn đề (`PROJECT-ASSET`: file phải bắt đầu bằng mã VA; `MANIFEST-STALE`; `MANIFEST-FLAG` AU-2). Đây là việc của chat dựng Pilot, có trước epic này. Đã thử dựng candidate từ `timeline.dynamic-editing.v2.14-slow-holds.json` và bỏ, vì register không khớp.
- **Quyết định đề xuất cho Owner (chưa làm):** TR-20/TR-24 giữ artwork đăng ký canvas hiện có (`placement: canvas`), vì artwork panel-sized chưa có và migrate không tốt hơn; TR-09/TR-23 giữ cut tới khi có matte; TR-32: áp `diagonal_split` + `split_keys` lên năm cặp `V_RCn_H` → `V_RCn_A` (overlay đặt trong clip A, không vắt qua chỗ cắt, peel 0,25 đến 0,4 s).
- **Việc kế:** sửa register để `video-check` xanh, dựng candidate với peel Recall, xuất A/B có tiếng và khung 2 fps, rồi để Owner chọn.
