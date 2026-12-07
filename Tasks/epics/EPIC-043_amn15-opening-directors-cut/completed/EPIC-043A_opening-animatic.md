# EPIC-043A — Opening animatic có tiếng

**Status:** ✅ Done (2026-12-06)
**Task type:** Execution
**Reasoning demand:** Medium — Khớp nhịp hình với thoại và cue âm thanh.
**Readiness:** Ready — Brief, các take thoại và mốc tích hợp đã có.
**Risk:** 🟡 — Thiếu hình hoặc Foley có thể khiến bản nháp khó đọc.
**Size:** S
**Source:** [Yêu cầu Owner và brief](../README.md)
**Epic:** [EPIC-043](../README.md)
**Gate:** De-risk
**Depends on:** Brief và asset v2 có sẵn.

## 1. Context and problem

### 1.2 Core problem

- **PRB-1** — Mốc tham chiếu 24 s chưa được kiểm trên cùng một bản ráp với timing thật của thoại, ping và khoảng lặng. Cần thấy cả cú ping lẫn phản ứng sau khi Cap xin dời hẹn.

### 1.3 Required inputs

| Input | Phần | Vai trò | Baseline |
| --- | --- | --- | --- |
| [Opening brief](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#51-opening-directors-cut--s00s03) | General, Yêu cầu theo shot, Kế hoạch §1–3 | Authoritative | Owner chốt 2026-12-06 |
| [Storyboard](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md) và [Sound Design](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06b_AUDIO_DESIGN.md) | §5.1, cue `T01a–T03` và mốc đo take | Authoritative | Storyboard v2.5 và audio design v2.3 |
| [Project v2](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/produce/VP-026_en/project.json) và [asset register](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/en/produce/VP-026_en/asset-register.md) | Inputs, `VA-01..05`, `VA-17` | Reference | VP-026 v2 |
| [Vidkit Timeline](../../../../tools/vidkit/docs/modules/timeline.md) và [FX keys](../../../../tools/vidkit/docs/fx/KEYS.md) | Track voice, overlay, audio và comic-panel | Authoritative | Cấu hình trên nhánh AMN-15 |

### 1.4 Scope

- **In-scope:** Ráp nháp `S00–S03`, thử ba ô tích lũy và cú ping, ghi mốc đo được, chuẩn bị brief gen asset và spec cho tính năng Vidkit thiếu đã xác minh.
- **Out-of-scope:** Ráp lại timeline tập chính, sửa code Vidkit hoặc xuất video cuối.
- **Invariants to preserve:** Một lần mỗi câu `T01a/T01b/T02/T03`, cùng giọng và thứ tự. Dùng Vidkit hiện có cho animatic. Ghi spec cho thay đổi cần thiết và bàn giao phần phát triển riêng. Placeholder nội bộ phải có nhãn. Ảnh tham chiếu bên thứ ba chỉ ở brief. Thời lượng theo nhịp diễn.

## 2. Evaluation criteria

- **CR-1 / PRB-1** — Xem được toàn bộ mạch opening với âm thanh và tìm được cue, asset còn tạm trước 043B.

## 3. Acceptance criteria

- [x] 1. (`CR-1`) Bản nháp có tiếng đi từ `S00` đến hết `S03`, theo shot và biểu cảm trong brief.
- [x] 2. (`CR-1`, `C1`) Ghi các timecode đã nghe/đo, gồm ping và khoảng lặng của gag, cùng gap hình/âm còn lại. Với hình hoặc hiệu ứng đồ họa thiếu, chuẩn bị brief gen có ảnh canon, kích thước, nền/alpha và đường dẫn đích. Với tính năng Vidkit thiếu đã tái hiện, ghi spec có cảnh và đầu vào tối thiểu, kết quả mong đợi, phạm vi tương thích và cách kiểm nghiệm thu.

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Ráp độc lập trên Vidkit với master hiện có, thoại thật và placeholder có nhãn cho cảnh đang thiếu.
- **Rationale:** Chốt nhịp từ bản có thể xem và nghe trước khi yêu cầu thêm artwork.
- **Decision / authority reference:** [Opening brief](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md#51-opening-directors-cut--s00s03) §Kế hoạch 1–3.

### 4.2 Execution plan

| Step | Target | Action | Result |
| --- | --- | --- | --- |
| 1 | `long/en/produce/VP-026_opening-directors-cut/` trong video Pilot | Tạo project riêng, timeline và asset register. Lấy cấu hình 1920×1080 @ 30 fps từ VP-026. | Nguồn opening độc lập |
| 2 | `timeline.json` của opening | Ráp montage, thử các ô tích lũy và gag; đặt ping rồi nối Cap và phản ứng Gemma bằng take gốc. | Timing từ `S00` đến `S03` |
| 3 | `build/` của opening và `owner-review/opening-directors-cut/production-notes.md` | Xuất preview có tiếng. Lưu mốc, brief gen và link spec theo từng thiếu hụt đã xác minh. | File nghe nhìn và các đầu vào cần chốt cho 043B |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Nếu panel động chưa hợp, dùng ba layout tĩnh tích lũy và cut theo nhịp cho animatic. Nếu thử nghiệm xác nhận một hành vi cần thiết chưa được Vidkit hỗ trợ, lưu spec riêng cạnh ghi chú sản xuất để AI khác phát triển. Nếu thiếu artwork/overlay hoặc âm, đánh dấu phần dùng tạm và tiếp tục animatic.
- **Stop conditions:** Nếu nguồn thoại hoặc master quyết định không đọc được, ghi thiếu gì và cách khôi phục trong Resume trước khi trình một bản đủ mạch.

## 5. Output

- Project riêng và animatic có tiếng trong thư mục `build/` của opening. Ghi chú và liên kết file trong `production-notes.md`.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| --- | --- | --- | --- | --- |
| 1 | `vidkit video-timeline <project>`; chạy clip từ đầu đến cuối | Đúng `S00–S03`, bốn take một lần mỗi take; có audio | [Preview và mốc đo](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/production-notes.md) | Pass |
| 2 | Đối chiếu `production-notes.md` với brief và asset thực tế | Các cue chính có mốc; mọi gap có nguồn hoặc hành động cụ thể | [Ghi chú và prompt](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/opening-directors-cut/production-notes.md#đầu-vào-cho-043b) | Pass |

- **Independent review:** 043C rà độc lập trên video 043B.
