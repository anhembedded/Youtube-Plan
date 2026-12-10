# EPIC-044F — Timeline Pilot 01 chạy bằng API đã bàn giao

**Status:** 🟡 In progress\
**Task type:** Execution\
**Reasoning demand:** High\
**Readiness:** Blocked — candidate đã dựng, chờ Owner xem/nghe và chốt cue trước khi thay bản mốc\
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

- [x] (CR-1) Candidate hoàn chỉnh, lint và render thành công; storyboard/âm thanh phản ánh những cue thực sự đổi.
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
| CR-1 | `video-check`, `video-build --lint-only --json`, `video-make`, `video-timeline` và kiểm frame | Đầu vào hợp lệ, video có tiếng, khung kiểm và mốc giữ nguyên | [QC](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/epic044f/QC.md) | Đã build và kiểm kỹ thuật; chờ Owner xem |

- **Independent review** Owner xem và nghe candidate Pilot.

## Resume

- **2026-12-10 · Candidate 044F đã có video.** Đổi tên 67 asset theo mã VA, giữ byte media, nguồn và giấy phép. Chuyển register về gốc video, `video-check` VP-027 exit 0. [Timeline xuất](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/timeline.candidate-044f.json) dùng v2.14 slow-holds, inset `placement: panel` ở TR-20/TR-24, 5 peel Reveal ở TR-32 và TR-10 theo ánh mắt Gemma. Giữ Opening D trong bản ghép, 83 take và nhịp học. Có MP4 toàn tập, A/B và frame 2 fps. TR-09/TR-23 dùng mốc trong bản này, các candidate v2.15 vẫn xem riêng. Việc còn mở là Owner xem trên điện thoại, take Leo, quyết định đưa các cue đã duyệt vào bản chính. [QC và link clip](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/epic044f/QC.md)

- **Đã xong (2026-12-09):** 044A–E trên main ([Handoff.md](../../../../Docs/Evidence/EPIC-044/Handoff.md)). Candidate timeline [timeline.candidate-recall-peel.json](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/timeline.candidate-recall-peel.json): `timeline.json` hiện hành cộng năm overlay peel 0,3 s (TR-32) đặt trong clip `V_RCn_A` (không vắt qua chỗ cắt), bỏ `move` zoom 1,02 của năm clip đáp án để chữ đứng yên. `video-timeline` báo 114 clip, 0 lỗi. Khung kiểm: [044F_recall-peel-candidate-frames.png](../../../../Docs/Evidence/EPIC-044/044F_recall-peel-candidate-frames.png) (139,7 đến 140,5 s: câu hỏi chuyển sang đáp án "Something came up.", chữ không dịch sau peel).
- **Chưa làm, đang chặn:** dựng candidate có tiếng và A/B. `video-check` trên `produce/VP-026_en` báo 53 lỗi `PROJECT-ASSET` (cộng `MANIFEST-STALE`): 53 hàng register (Foley `opening-*`, `VA-14x/15x`, `VA-284..327` ảnh `final-pacing`) có tên file không bắt đầu bằng mã VA và giấy phép khác đúng chữ `In-house`. Tôi đã định đổi giấy phép các hàng này thành `In-house` để qua kiểm tra; việc đó bị chặn và tôi không làm: đổi chữ giấy phép chỉ để qua kiểm tra là sửa hồ sơ nguồn gốc, thuộc quyết định của Owner (hoặc chat dựng Pilot).
- **Owner chọn một trong hai:** (a) đổi tên các file thành `VA-nnn_…` và sửa đường dẫn trong timeline (đúng quy tắc, nhiều việc); (b) xác nhận bằng lời rằng các hàng đó được ghi `In-house` (Foley là ElevenLabs do Owner giao, art là bản tự làm) và cho phép sửa cột giấy phép.
- **Sau đó:** tạo `produce/VP-027_recall-peel/project.json` (sao `VP-026_en`, đổi `inputs.timeline` thành candidate), `video-make`, xuất A/B có tiếng và khung 2 fps quanh năm điểm Recall, để Owner xem. TR-20/TR-24 giữ artwork đăng ký canvas (`placement: canvas`); TR-09/TR-23 giữ cut (chưa có matte).
